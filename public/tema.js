// Se carga antes que la página para que no parpadee en claro
let temaGuardado = null;
try {
  temaGuardado = localStorage.getItem("tema");
} catch (error) {
  temaGuardado = null;
}

const sistemaOscuro = window.matchMedia("(prefers-color-scheme: dark)").matches;
let temaActual = temaGuardado;
if (temaActual === null) {
  temaActual = sistemaOscuro ? "oscuro" : "claro";
}
document.documentElement.dataset.tema = temaActual;

document.addEventListener("DOMContentLoaded", () => {
  const boton = document.querySelector("#boton-tema");
  boton.setAttribute("aria-pressed", temaActual === "oscuro");

  boton.addEventListener("click", () => {
    if (temaActual === "oscuro") {
      temaActual = "claro";
    } else {
      temaActual = "oscuro";
    }
    document.documentElement.dataset.tema = temaActual;
    boton.setAttribute("aria-pressed", temaActual === "oscuro");
    try {
      localStorage.setItem("tema", temaActual);
    } catch (error) {
      console.warn("No se ha podido recordar el tema");
    }
  });
});
