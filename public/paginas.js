const FILAS_POR_PAGINA = 12;
const filtroEstacion = document.querySelector("#filtro-estacion");

const paginarTabla = (tabla) => {
  const filas = tabla.querySelectorAll("tr");
  // El filtro solo afecta a las tablas de cada día
  const esDeUnDia = tabla.closest("details") !== null;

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
  const numeroTotal = document.createElement("span");
  const texto = document.createElement("span");
  texto.append(palabraPagina, " ", numeroPagina, " ", palabraDe, " ", numeroTotal);
  const botonSiguiente = document.createElement("button");
  botonSiguiente.textContent = "Siguiente";
  botonSiguiente.dataset.t = "siguiente";

  const navegacion = document.createElement("nav");
  navegacion.append(botonAnterior, texto, botonSiguiente);
  tabla.after(navegacion);

  const buscarFilasElegidas = () => {
    const elegidas = [];
    // Se empieza en 1 porque la primera fila es la cabecera
    for (let i = 1; i < filas.length; i++) {
      const estacion = filas[i].cells[0].textContent;
      if (!esDeUnDia || filtroEstacion.value === "" || estacion === filtroEstacion.value) {
        elegidas.push(filas[i]);
      }
      filas[i].hidden = true;
    }
    return elegidas;
  };

  const mostrarPagina = () => {
    const elegidas = buscarFilasElegidas();
    const totalPaginas = Math.ceil(elegidas.length / FILAS_POR_PAGINA);
    const primera = (paginaActual - 1) * FILAS_POR_PAGINA;
    const ultima = paginaActual * FILAS_POR_PAGINA;
    for (let i = 0; i < elegidas.length; i++) {
      elegidas[i].hidden = i < primera || i >= ultima;
    }
    numeroPagina.textContent = paginaActual;
    numeroTotal.textContent = totalPaginas;
    botonAnterior.disabled = paginaActual === 1;
    botonSiguiente.disabled = paginaActual === totalPaginas;
    navegacion.hidden = totalPaginas <= 1;
  };

  botonAnterior.addEventListener("click", () => {
    paginaActual = paginaActual - 1;
    mostrarPagina();
  });
  botonSiguiente.addEventListener("click", () => {
    paginaActual = paginaActual + 1;
    mostrarPagina();
  });
  filtroEstacion.addEventListener("change", () => {
    paginaActual = 1;
    mostrarPagina();
  });

  mostrarPagina();
};

const tablas = document.querySelectorAll("table");
for (const tabla of tablas) {
  paginarTabla(tabla);
}
