/**
 * Página inicial da aplicação.
 *
 * Redireciona automaticamente para a página de vendas,
 * que é a funcionalidade principal da aplicação.
 */

import { redirect } from "next/navigation";

/**
 * Componente da página inicial.
 *
 * Redireciona imediatamente para /sales usando o redirect do Next.js,
 * garantindo que o usuário sempre inicie na listagem de vendas.
 */
export default function HomePage() {
  redirect("/sales");
}
