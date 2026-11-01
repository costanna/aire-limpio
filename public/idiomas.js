const textos = {
  es: {
    titulo: "Aire limpio: calidad del aire en Barcelona",
    ciudad: "Barcelona · estaciones de medición",
    lema: "Lo que han medido las estaciones de la ciudad, hora a hora.",
    datosHasta: "Datos hasta el",
    tema: "Modo oscuro",
    ciudadHoy: "La ciudad, último día con datos",
    notaTermometros: "Cada termómetro se llena hasta el límite diario de la Unión Europea para 2030. Verde hasta la mitad, ámbar por encima y rojo si lo supera. Los colores son de esta página, no un índice oficial.",
    limite: "Límite",
    avisos: "Avisos de NO2",
    textoAvisos: "Salta un aviso cuando una hora pasa de 200 µg/m³.",
    sinAvisos: "No hay ningún aviso.",
    resumen: "Resumen por contaminante",
    textoResumen: "Media de todas las estaciones en el último día con datos, y el día más alto de todo el histórico.",
    medias: "Medias diarias",
    textoMedias: "Últimos 7 días. Hacen falta al menos 18 horas válidas para calcular una media.",
    fecha: "Fecha",
    hora: "Hora",
    estacion: "Estación",
    contaminante: "Contaminante",
    media: "Media",
    sinMedia: "sin media",
    ultimoDia: "Último día con datos",
    diaMaximo: "Día con la media más alta",
    datosDe: "Datos de",
    licencia: "licencia",
    todas: "Todas",
    anterior: "Anterior",
    siguiente: "Siguiente",
    pagina: "Página",
    de: "de",
  },
  ca: {
    titulo: "Aire limpio: qualitat de l'aire a Barcelona",
    ciudad: "Barcelona · estacions de mesura",
    lema: "El que han mesurat les estacions de la ciutat, hora a hora.",
    datosHasta: "Dades fins al",
    tema: "Mode fosc",
    ciudadHoy: "La ciutat, últim dia amb dades",
    notaTermometros: "Cada termòmetre s'omple fins al límit diari de la Unió Europea per al 2030. Verd fins a la meitat, ambre per sobre i vermell si el supera. Els colors són d'aquesta pàgina, no un índex oficial.",
    limite: "Límit",
    avisos: "Avisos de NO2",
    textoAvisos: "Salta un avís quan una hora passa de 200 µg/m³.",
    sinAvisos: "No hi ha cap avís.",
    resumen: "Resum per contaminant",
    textoResumen: "Mitjana de totes les estacions l'últim dia amb dades, i el dia més alt de tot l'històric.",
    medias: "Mitjanes diàries",
    textoMedias: "Últims 7 dies. Calen almenys 18 hores vàlides per calcular una mitjana.",
    fecha: "Data",
    hora: "Hora",
    estacion: "Estació",
    contaminante: "Contaminant",
    media: "Mitjana",
    sinMedia: "sense mitjana",
    ultimoDia: "Últim dia amb dades",
    diaMaximo: "Dia amb la mitjana més alta",
    datosDe: "Dades de",
    licencia: "llicència",
    todas: "Totes",
    anterior: "Anterior",
    siguiente: "Següent",
    pagina: "Pàgina",
    de: "de",
  },
  en: {
    titulo: "Aire limpio: air quality in Barcelona",
    ciudad: "Barcelona · monitoring stations",
    lema: "What the city's stations have measured, hour by hour.",
    datosHasta: "Data up to",
    tema: "Dark mode",
    ciudadHoy: "The city, latest day with data",
    notaTermometros: "Each thermometer fills up to the European Union daily limit for 2030. Green up to half, amber above that and red if it goes over. The colours belong to this page, they are not an official index.",
    limite: "Limit",
    avisos: "NO2 alerts",
    textoAvisos: "An alert is raised when one hour goes over 200 µg/m³.",
    sinAvisos: "There are no alerts.",
    resumen: "Summary by pollutant",
    textoResumen: "Average of all stations on the latest day with data, and the highest day on record.",
    medias: "Daily averages",
    textoMedias: "Last 7 days. At least 18 valid hours are needed to calculate an average.",
    fecha: "Date",
    hora: "Hour",
    estacion: "Station",
    contaminante: "Pollutant",
    media: "Average",
    sinMedia: "no average",
    ultimoDia: "Latest day with data",
    diaMaximo: "Day with the highest average",
    datosDe: "Data from",
    licencia: "licence",
    todas: "All",
    anterior: "Previous",
    siguiente: "Next",
    pagina: "Page",
    de: "of",
  },
};

const formatos = { es: "es-ES", ca: "ca-ES", en: "en-GB" };

const cambiarIdioma = (idioma) => {
  document.documentElement.lang = idioma;
  document.title = textos[idioma].titulo;

  const elementos = document.querySelectorAll("[data-t]");
  for (const elemento of elementos) {
    elemento.textContent = textos[idioma][elemento.dataset.t];
  }

  const conEtiqueta = document.querySelectorAll("[data-t-etiqueta]");
  for (const elemento of conEtiqueta) {
    const etiqueta = textos[idioma][elemento.dataset.tEtiqueta];
    elemento.setAttribute("aria-label", etiqueta);
    elemento.setAttribute("title", etiqueta);
  }

  const fechas = document.querySelectorAll("time");
  for (const elemento of fechas) {
    const fecha = new Date(elemento.getAttribute("datetime"));
    elemento.textContent = fecha.toLocaleDateString(formatos[idioma], {
      day: "numeric",
      month: "long",
      year: "numeric",
      timeZone: "UTC",
    });
  }

  const numeros = document.querySelectorAll("data");
  for (const elemento of numeros) {
    elemento.textContent = Number(elemento.value).toLocaleString(formatos[idioma]);
  }

  const botones = document.querySelectorAll("[data-idioma]");
  for (const boton of botones) {
    boton.setAttribute("aria-pressed", boton.dataset.idioma === idioma);
  }
};

let idiomaInicial = null;
try {
  idiomaInicial = localStorage.getItem("idioma");
} catch (error) {
  idiomaInicial = null;
}
if (idiomaInicial === null) {
  idiomaInicial = navigator.language.slice(0, 2);
}
if (textos[idiomaInicial] === undefined) {
  idiomaInicial = "en";
}

const botonesDeIdioma = document.querySelectorAll("[data-idioma]");
for (const boton of botonesDeIdioma) {
  boton.addEventListener("click", () => {
    cambiarIdioma(boton.dataset.idioma);
    try {
      localStorage.setItem("idioma", boton.dataset.idioma);
    } catch (error) {
      console.warn("No se ha podido recordar el idioma");
    }
  });
}

cambiarIdioma(idiomaInicial);
