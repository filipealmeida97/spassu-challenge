/**
 * Componente de modal de confirmação de exclusão.
 *
 * Exibe um diálogo pedindo confirmação antes de executar
 * uma ação destrutiva como a exclusão de um registro.
 * Reutilizável em qualquer parte da aplicação.
 */

"use client";

/**
 * Props do componente DeleteConfirmModal.
 */
interface DeleteConfirmModalProps {
  /** Título do modal exibido no cabeçalho */
  title: string;
  /** Mensagem de confirmação descrevendo o que será excluído */
  message: string;
  /** Callback chamado quando o usuário confirma a exclusão */
  onConfirm: () => void;
  /** Callback chamado quando o usuário cancela ou fecha o modal */
  onCancel: () => void;
}

/**
 * Modal de confirmação antes de executar uma ação destrutiva.
 *
 * Exibe um aviso claro ao usuário sobre o que será excluído
 * e oferece dois botões: confirmar (danger) e cancelar (ghost).
 */
export function DeleteConfirmModal({
  title,
  message,
  onConfirm,
  onCancel,
}: DeleteConfirmModalProps) {
  return (
    <div className="modal-overlay" onClick={onCancel}>
      <div
        className="modal-content"
        style={{ maxWidth: 440 }}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="modal-header">
          <h2 className="modal-title">{title}</h2>
          <button className="btn btn-ghost" onClick={onCancel}>
            ✕
          </button>
        </div>

        <p style={{ color: "var(--color-text-muted)", marginBottom: 24 }}>
          {message}
        </p>

        <div style={{ display: "flex", justifyContent: "flex-end", gap: 8 }}>
          <button className="btn btn-ghost" onClick={onCancel}>
            Cancelar
          </button>
          <button className="btn btn-danger" onClick={onConfirm}>
            Confirmar Exclusão
          </button>
        </div>
      </div>
    </div>
  );
}
