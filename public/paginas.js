const FILAS_POR_PAGINA = 12;

const paginarTabla = (tabla) => {
  const filas = tabla.querySelectorAll("tr");
  // La primera fila es la cabecera
  const totalFilas = filas.length - 1;
  const totalPaginas = Math.ceil(totalFilas / FILAS_POR_PAGINA);
  if (totalPaginas <= 1) {
    return;
  }

  let paginaActual = 1;

  const botonAnterior = document.createElement("button");
  botonAnterior.textContent = "Anterior";
  botonAnterior.dataset.t = "anterior";
  const palabraPagina = document.createElement("span");
  palabraPagina.textContent = "Página";
  palabraPagina.dataset.t = "pagina";
  const numeroPagina = document.createElement("span");
  const palabraDe = document.createElement("span");
  palabraDe.textContent = "de";
  palabraDe.dataset.t = "de";
  const texto = document.createElement("span");
  texto.append(palabraPagina, " ", numeroPagina, " ", palabraDe, " " + totalPaginas);
  const botonSiguiente = document.createElement("button");
  botonSiguiente.textContent = "Siguiente";
  botonSiguiente.dataset.t = "siguiente";

  const navegacion = document.createElement("nav");
  navegacion.append(botonAnterior, texto, botonSiguiente);
  tabla.after(navegacion);

  const mostrarPagina = () => {
    const primera = (paginaActual - 1) * FILAS_POR_PAGINA + 1;
    const ultima = paginaActual * FILAS_POR_PAGINA;
    for (let i = 1; i <= totalFilas; i++) {
      filas[i].hidden = i < primera || i > ultima;
    }
    numeroPagina.textContent = paginaActual;
    botonAnterior.disabled = paginaActual === 1;
    botonSiguiente.disabled = paginaActual === totalPaginas;
  };

  botonAnterior.addEventListener("click", () => {
    paginaActual = paginaActual - 1;
    mostrarPagina();
  });
  botonSiguiente.addEventListener("click", () => {
    paginaActual = paginaActual + 1;
    mostrarPagina();
  });

  mostrarPagina();
};

const tablas = document.querySelectorAll("table");
for (const tabla of tablas) {
  paginarTabla(tabla);
}
