export function lerCatalogo(resposta) {
  if (resposta.status !== 200) return null;

  try {
    const catalogo = resposta.json();
    return Array.isArray(catalogo) ? catalogo : null;
  } catch {
    return null;
  }
}
