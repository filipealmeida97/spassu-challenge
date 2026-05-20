/**
 * Modal de formulário para criação e edição de vendas.
 *
 * Exibe um formulário completo com os dados da venda (nota fiscal,
 * data/hora, cliente, vendedor) e uma lista dinâmica de itens
 * onde o usuário pode adicionar, editar e remover produtos.
 *
 * Usa react-hook-form para gerenciamento do formulário e validação.
 */

"use client";

import { useEffect, useState } from "react";
import { useForm, useFieldArray } from "react-hook-form";
import type { Sale, SaleInput, Customer, Salesperson, Product } from "@/types";
import { customerService, salespersonService, productService } from "@/services/api";

/**
 * Props do componente SaleFormModal.
 */
interface SaleFormModalProps {
  /**
   * Venda a ser editada. Null quando for criação de nova venda.
   */
  sale: Sale | null;
  /**
   * Callback chamado ao submeter o formulário com os dados válidos.
   */
  onSubmit: (data: SaleInput) => Promise<void>;
  /**
   * Callback chamado quando o usuário fecha o modal sem salvar.
   */
  onClose: () => void;
}

/**
 * Modal de formulário para criar ou editar uma venda.
 *
 * Carrega as listas de clientes, vendedores e produtos da API
 * ao montar o componente. Quando recebe uma venda via prop,
 * pré-preenche o formulário com os dados existentes para edição.
 *
 * A lista de itens é dinâmica — o usuário pode adicionar e remover
 * quantos itens quiser, com validação de quantidade maior que zero.
 */
export function SaleFormModal({ sale, onSubmit, onClose }: SaleFormModalProps) {
  const isEditing = sale !== null;

  // Listas carregadas da API para os selects do formulário
  const [customers, setCustomers] = useState<Customer[]>([]);
  const [salespersons, setSalespersons] = useState<Salesperson[]>([]);
  const [products, setProducts] = useState<Product[]>([]);
  const [isLoadingOptions, setIsLoadingOptions] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const {
    register,
    handleSubmit,
    control,
    formState: { errors },
  } = useForm<SaleInput>({
    defaultValues: isEditing
      ? {
          invoice_number: sale.invoice_number,
          // Converte a data ISO para o formato aceito pelo input datetime-local
          datetime: sale.datetime.slice(0, 16),
          customer: sale.customer.id,
          salesperson: sale.salesperson.id,
          items: sale.items.map((item) => ({
            product: item.product.id,
            quantity: item.quantity,
          })),
        }
      : {
          invoice_number: "",
          datetime: "",
          customer: undefined,
          salesperson: undefined,
          items: [{ product: undefined as unknown as number, quantity: 1 }],
        },
  });

  // useFieldArray gerencia a lista dinâmica de itens da venda
  const { fields, append, remove } = useFieldArray({
    control,
    name: "items",
  });

  /**
   * Carrega clientes, vendedores e produtos da API ao montar o componente.
   * Usa Promise.all para executar as três requisições em paralelo.
   */
  useEffect(() => {
    const loadOptions = async () => {
      setIsLoadingOptions(true);

      try {
        const [customersResponse, salespersonsResponse, productsResponse] =
          await Promise.all([
            customerService.list({ page_size: 100 }),
            salespersonService.list({ page_size: 100 }),
            productService.list({ page_size: 100 }),
          ]);

        setCustomers(customersResponse.data.results);
        setSalespersons(salespersonsResponse.data.results);
        setProducts(productsResponse.data.results);
      } catch {
        // Erro silencioso — os selects ficarão vazios e o usuário não poderá submeter
      } finally {
        setIsLoadingOptions(false);
      }
    };

    loadOptions();
  }, []);

  /**
   * Processa o submit do formulário.
   * Converte os IDs de string (vindos do select) para número antes de enviar.
   *
   * @param formData - Dados do formulário validados pelo react-hook-form.
   */
  const handleFormSubmit = async (formData: SaleInput) => {
    setIsSubmitting(true);

    try {
      // Os selects retornam strings, mas a API espera números
      const normalizedData: SaleInput = {
        ...formData,
        customer: Number(formData.customer),
        salesperson: Number(formData.salesperson),
        items: formData.items.map((item) => ({
          product: Number(item.product),
          quantity: Number(item.quantity),
        })),
      };

      await onSubmit(normalizedData);
    } finally {
      setIsSubmitting(false);
    }
  };

  /**
   * Adiciona uma nova linha vazia na lista de itens da venda.
   */
  const handleAddItem = () => {
    append({ product: undefined as unknown as number, quantity: 1 });
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      {/* Impede que cliques dentro do modal fechem o overlay */}
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h2 className="modal-title">
            {isEditing ? "Editar Venda" : "Nova Venda"}
          </h2>
          <button className="btn btn-ghost" onClick={onClose}>
            ✕
          </button>
        </div>

        {isLoadingOptions ? (
          <div className="state-loading">Carregando dados...</div>
        ) : (
          <form onSubmit={handleSubmit(handleFormSubmit)}>
            {/* ================================================================
                DADOS DA VENDA
                ================================================================ */}
            <div className="form-group">
              <label className="form-label">Número da Nota Fiscal</label>
              <input
                className="form-input"
                placeholder="Ex: NF-001"
                {...register("invoice_number", {
                  required: "O número da nota fiscal é obrigatório.",
                })}
              />
              {errors.invoice_number && (
                <span className="form-error">{errors.invoice_number.message}</span>
              )}
            </div>

            <div className="form-group">
              <label className="form-label">Data e Hora</label>
              <input
                type="datetime-local"
                className="form-input"
                {...register("datetime", {
                  required: "A data e hora da venda são obrigatórias.",
                })}
              />
              {errors.datetime && (
                <span className="form-error">{errors.datetime.message}</span>
              )}
            </div>

            <div className="form-group">
              <label className="form-label">Cliente</label>
              <select
                className="form-select"
                {...register("customer", {
                  required: "Selecione um cliente.",
                })}
              >
                <option value="">Selecione um cliente...</option>
                {customers.map((customer) => (
                  <option key={customer.id} value={customer.id}>
                    {customer.name}
                  </option>
                ))}
              </select>
              {errors.customer && (
                <span className="form-error">{errors.customer.message}</span>
              )}
            </div>

            <div className="form-group">
              <label className="form-label">Vendedor</label>
              <select
                className="form-select"
                {...register("salesperson", {
                  required: "Selecione um vendedor.",
                })}
              >
                <option value="">Selecione um vendedor...</option>
                {salespersons.map((salesperson) => (
                  <option key={salesperson.id} value={salesperson.id}>
                    {salesperson.name}
                  </option>
                ))}
              </select>
              {errors.salesperson && (
                <span className="form-error">{errors.salesperson.message}</span>
              )}
            </div>

            {/* ================================================================
                ITENS DA VENDA
                ================================================================ */}
            <div style={{ marginBottom: 16 }}>
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  marginBottom: 8,
                }}
              >
                <label className="form-label">Itens da Venda</label>
                <button
                  type="button"
                  className="btn btn-ghost"
                  onClick={handleAddItem}
                >
                  + Adicionar Item
                </button>
              </div>

              {/* Lista dinâmica de itens */}
              {fields.map((field, index) => (
                <div
                  key={field.id}
                  style={{
                    display: "grid",
                    gridTemplateColumns: "1fr 80px 36px",
                    gap: 8,
                    marginBottom: 8,
                    alignItems: "start",
                  }}
                >
                  {/* Select de produto */}
                  <div>
                    <select
                      className="form-select"
                      {...register(`items.${index}.product`, {
                        required: "Selecione um produto.",
                      })}
                    >
                      <option value="">Produto...</option>
                      {products.map((product) => (
                        <option key={product.id} value={product.id}>
                          {product.code} — {product.description} (R${" "}
                          {parseFloat(product.unit_price).toFixed(2)})
                        </option>
                      ))}
                    </select>
                    {errors.items?.[index]?.product && (
                      <span className="form-error">
                        {errors.items[index]?.product?.message}
                      </span>
                    )}
                  </div>

                  {/* Input de quantidade */}
                  <div>
                    <input
                      type="number"
                      min={1}
                      className="form-input"
                      placeholder="Qtd"
                      {...register(`items.${index}.quantity`, {
                        required: "Informe a quantidade.",
                        min: { value: 1, message: "Mínimo 1." },
                      })}
                    />
                    {errors.items?.[index]?.quantity && (
                      <span className="form-error">
                        {errors.items[index]?.quantity?.message}
                      </span>
                    )}
                  </div>

                  {/* Botão de remover item — desabilitado se for o único */}
                  <button
                    type="button"
                    className="btn btn-danger"
                    onClick={() => remove(index)}
                    disabled={fields.length === 1}
                    title="Remover item"
                    style={{ padding: "8px 10px" }}
                  >
                    🗑️
                  </button>
                </div>
              ))}
            </div>

            {/* ================================================================
                BOTÕES DE AÇÃO
                ================================================================ */}
            <div style={{ display: "flex", justifyContent: "flex-end", gap: 8 }}>
              <button
                type="button"
                className="btn btn-ghost"
                onClick={onClose}
                disabled={isSubmitting}
              >
                Cancelar
              </button>
              <button
                type="submit"
                className="btn btn-primary"
                disabled={isSubmitting}
              >
                {isSubmitting
                  ? "Salvando..."
                  : isEditing
                  ? "Salvar Alterações"
                  : "Registrar Venda"}
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
}
