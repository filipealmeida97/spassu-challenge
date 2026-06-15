/**
 * Componente de campo de busca com debounce.
 */

"use client";

import { useState, useEffect } from "react";

interface SearchInputProps {
  placeholder?: string;
  onSearch: (term: string) => void;
}

const DEBOUNCE_DELAY_MS = 400;

export function SearchInput({ placeholder, onSearch }: SearchInputProps) {
  const [inputValue, setInputValue] = useState("");

  useEffect(() => {
    const debounceTimer = setTimeout(() => {
      onSearch(inputValue);
    }, DEBOUNCE_DELAY_MS);

    return () => clearTimeout(debounceTimer);
  }, [inputValue, onSearch]);

  return (
    <input
      type="text"
      className="max-w-[400px] w-full px-3 py-2 border border-gray-200 rounded-lg text-sm text-gray-900 bg-white transition-colors duration-150 focus:outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-600/10"
      placeholder={placeholder ?? "Buscar..."}
      value={inputValue}
      onChange={(e) => setInputValue(e.target.value)}
    />
  );
}
