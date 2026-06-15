/**
 * Modal de formulário para criação e edição de vendas.
 */

"use client";

import { useEffect, useState } from "react";
import { useForm, useFieldArray } from "react-hook-form";
import type { Sale, SaleInput, Customer, Salesperson, Product } from "@/types";
import { customerService, salespersonService, productService } from "@/services/api";

interface SaleFormModalProps {
  sale: Sale | null;
  onSubmit: (data: SaleInput) => Promise<void>;
  onClose: () => void;
}

// Classes reutilizáveis locais
const btnBase = "inline-flex items-center gap-1.5 px-2 py-2 rounded-lg text-sm font-medium cursor-pointer border-0 transition-colors duration-150 disabled:opacity-50 disabled:cursor-not-allowed";
const btnPrimary = `${btnBase} bg-blue-600 text-white hover:bg-blue-700`;
const btnGhost = `${btnBase} bg-transparent text-gray-500 border border-gray-200 hover:bg-gray-50`;
const btnDanger = `${btnBase} bg-red-600 text-white hover:bg-red-700`;

const inputBase = "w-full px-3 py-2 border border-gray-200 rounded-lg text-sm text-gray-900 bg-white transition-colors duration-150 focus:outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-600/10";

export function SaleFormModal({ sale, onSubmit, onClose }: SaleFormModalProps) {
  const isEditing = sale !== null;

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

  const { fields, append, remove } = useFieldArray({ control, name: "items" });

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
        // selects ficarão vazios
      } finally {
        setIsLoadingOptions(false);
      }
    };
    loadOptions();
  }, []);

  const handleFormSubmit = async (formData: SaleInput) => {
    setIsSubmitting(true);
    try {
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

  const handleAddItem = () => {
    append({ product: undefined as unknown as number, quantity: 1 });
  };

  return (
    <div
      className="fixed inset-0 bg-black/50 flex items-center justify-center z-[200] p-6"
      onClick={onClose}
    >
      <div
        className="bg-white rounded-lg shadow-md w-full max-w-2xl max-h-[90vh] overflow-y-auto p-6"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Cabeçalho do modal */}
        <div className="flex items-center justify-between mb-6">
          <h2 className="text-lg font-semibold">
            {isEditing ? "Editar Venda" : "Nova Venda"}
          </h2>
          <button className={btnGhost} onClick={onClose}>✕</button>
        </div>

        {isLoadingOptions ? (
          <div className="text-center py-12 text-gray-500">Carregando dados...</div>
        ) : (
          <form onSubmit={handleSubmit(handleFormSubmit)}>
            {/* Nota Fiscal */}
            <div className="flex flex-col gap-1 mb-4">
              <label className="text-sm font-medium text-gray-900">Número da Nota Fiscal</label>
              <input
                className={inputBase}
                placeholder="Ex: NF-001"
                {...register("invoice_number", { required: "O número da nota fiscal é obrigatório." })}
              />
              {errors.invoice_number && (
                <span className="text-xs text-red-600">{errors.invoice_number.message}</span>
              )}
            </div>

            {/* Data e Hora */}
            <div className="flex flex-col gap-1 mb-4">
              <label className="text-sm font-medium text-gray-900">Data e Hora</label>
              <input
                type="datetime-local"
                className={inputBase}
                {...register("datetime", { required: "A data e hora da venda são obrigatórias." })}
              />
              {errors.datetime && (
                <span className="text-xs text-red-600">{errors.datetime.message}</span>
              )}
            </div>

            {/* Cliente */}
            <div className="flex flex-col gap-1 mb-4">
              <label className="text-sm font-medium text-gray-900">Cliente</label>
              <select
                className={inputBase}
                {...register("customer", { required: "Selecione um cliente." })}
              >
                <option value="">Selecione um cliente...</option>
                {customers.map((customer) => (
                  <option key={customer.id} value={customer.id}>
                    {customer.name}
                  </option>
                ))}
              </select>
              {errors.customer && (
                <span className="text-xs text-red-600">{errors.customer.message}</span>
              )}
            </div>

            {/* Vendedor */}
            <div className="flex flex-col gap-1 mb-4">
              <label className="text-sm font-medium text-gray-900">Vendedor</label>
              <select
                className={inputBase}
                {...register("salesperson", { required: "Selecione um vendedor." })}
              >
                <option value="">Selecione um vendedor...</option>
                {salespersons.map((salesperson) => (
                  <option key={salesperson.id} value={salesperson.id}>
                    {salesperson.name}
                  </option>
                ))}
              </select>
              {errors.salesperson && (
                <span className="text-xs text-red-600">{errors.salesperson.message}</span>
              )}
            </div>

            {/* Itens da Venda */}
            <div className="mb-4">
              <div className="flex justify-between items-center mb-2">
                <label className="text-sm font-medium text-gray-900">Itens da Venda</label>
                <button type="button" className={btnGhost} onClick={handleAddItem}>
                  + Adicionar Item
                </button>
              </div>

              {fields.map((field, index) => (
                <div
                  key={field.id}
                  className="grid gap-2 mb-2 items-start"
                  style={{ gridTemplateColumns: "1fr 80px 36px" }}
                >
                  <div>
                    <select
                      className={inputBase}
                      {...register(`items.${index}.product`, { required: "Selecione um produto." })}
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
                      <span className="text-xs text-red-600">
                        {errors.items[index]?.product?.message}
                      </span>
                    )}
                  </div>

                  <div>
                    <input
                      type="number"
                      min={1}
                      className={inputBase}
                      placeholder="Qtd"
                      {...register(`items.${index}.quantity`, {
                        required: "Informe a quantidade.",
                        min: { value: 1, message: "Mínimo 1." },
                      })}
                    />
                    {errors.items?.[index]?.quantity && (
                      <span className="text-xs text-red-600">
                        {errors.items[index]?.quantity?.message}
                      </span>
                    )}
                  </div>

                  <button
                    type="button"
                    className={`${btnDanger} py-2`}
                    onClick={() => remove(index)}
                    disabled={fields.length === 1}
                    title="Remover item"
                  >
                  🗑️
                  </button>
                </div>
              ))}
            </div>

            {/* Botões de ação */}
            <div className="flex justify-end gap-2">
              <button type="button" className={btnGhost} onClick={onClose} disabled={isSubmitting}>
                Cancelar
              </button>
              <button type="submit" className={btnPrimary} disabled={isSubmitting}>
                {isSubmitting
                  ? "Salvando..."
                  : isEditing
                  ? "Salvar"
                  : "Registrar Venda"}
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
}
