/**
 * Modal de confirmação de exclusão.
 */

"use client";

interface DeleteConfirmModalProps {
  title: string;
  message: string;
  onConfirm: () => void;
  onCancel: () => void;
}

const btnBase = "inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-sm font-medium cursor-pointer border-0 transition-colors duration-150 disabled:opacity-50 disabled:cursor-not-allowed";

export function DeleteConfirmModal({ title, message, onConfirm, onCancel }: DeleteConfirmModalProps) {
  return (
    <div
      className="fixed inset-0 bg-black/50 flex items-center justify-center z-[200] p-6"
      onClick={onCancel}
    >
      <div
        className="bg-white rounded-lg shadow-md w-full max-w-[440px] max-h-[90vh] overflow-y-auto p-6"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between mb-6">
          <h2 className="text-lg font-semibold">{title}</h2>
          <button
            className={`${btnBase} bg-transparent text-gray-500 border border-gray-200 hover:bg-gray-50`}
            onClick={onCancel}
          >
            ✕
          </button>
        </div>

        <p className="text-gray-500 mb-6">{message}</p>

        <div className="flex justify-end gap-2">
          <button
            className={`${btnBase} bg-transparent text-gray-500 border border-gray-200 hover:bg-gray-50`}
            onClick={onCancel}
          >
            Cancelar
          </button>
          <button
            className={`${btnBase} bg-red-600 text-white hover:bg-red-700`}
            onClick={onConfirm}
          >
            Confirmar Exclusão
          </button>
        </div>
      </div>
    </div>
  );
}
