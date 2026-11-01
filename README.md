# Aire limpio

[English version](#aire-limpio-english)

Demo: https://aire-limpio-tau.vercel.app

Proyecto en Python con los datos abiertos de calidad del aire de Barcelona. Descarga las medidas por hora, descarta las que no valen, guarda las buenas en SQLite y saca las medias diarias y los avisos de NO2.

Los datos reales vienen con huecos y errores. Las reglas para tratarlos están en [SPEC.md](SPEC.md).

## Capturas

![Modo claro](docs/capturas/claro.png)

![Modo oscuro](docs/capturas/oscuro.png)

<img src="docs/capturas/movil.png" alt="Vista en el móvil" width="300">

## Instalación

En Windows:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Uso

En este orden:

```
python descargar.py
python guardar.py
python informe.py
```

`descargar.py` baja el CSV, `guardar.py` lo valida y lo guarda en `datos/aire.db`, e `informe.py` imprime las medias y los avisos y crea la página `public/index.html`, que Vercel publica cuando se sube al repositorio.

La página muestra un termómetro por contaminante frente al límite diario de la Unión Europea, un resumen de la ciudad y las medias diarias por estación. Las medias diarias se pueden filtrar por estación. Está en castellano, catalán e inglés y tiene modo oscuro.

## Código

- `descargar.py`, `validar.py` y `guardar.py`: traen, comprueban y guardan las medidas.
- `calculos.py`: medias y avisos.
- `pagina.py`: el HTML.
- `constantes.py`: nombres, unidades y límites.

El CSV del portal solo trae los últimos días. El histórico se va acumulando en la base de datos cada vez que se descarga y se guarda.

La descarga diaria se hace desde un ordenador propio, con una tarea programada que ejecuta `descargar.py`, `guardar.py`, `informe.py` y `subir.py`. Este último sube los datos al repositorio y Vercel publica la página. No se usa GitHub Actions porque el portal responde `403 Forbidden` a sus servidores.

## Tests

```
pytest
```

## Datos

[Qualitat de l'aire](https://opendata-ajuntament.barcelona.cat/data/dataset/qualitat-aire-detall-bcn), Open Data BCN (Ajuntament de Barcelona), licencia CC BY 4.0.

## Problemas que me encontré

- **El portal bloquea a GitHub Actions.** La descarga funcionaba en mi ordenador y daba `403 Forbidden` desde GitHub. En vez de saltarme el bloqueo, la programé en mi ordenador.
- **Una unidad que no cuadra.** La tabla del portal dice que el Black Carbon va en µg/m³, pero sus valores no caben dentro de las PM2.5. Lo muestro en ng/m³ y lo explico en la [spec](SPEC.md).
- **Códigos sin documentar.** El 11 lo identifiqué como PM1 con los datos de la Generalitat. El 901 solo trae ceros y lo dejo fuera.
- **Datos con huecos.** Con menos de 18 horas válidas no calculo la media del día.

Las decisiones de diseño están en [docs/adr](docs/adr).

---

# Aire limpio (English)

[Versión en castellano](#aire-limpio)

Demo: https://aire-limpio-tau.vercel.app

A Python project that uses Barcelona's open air quality data. It downloads the hourly measurements, discards the invalid ones, stores the good ones in SQLite and produces daily averages and NO2 alerts.

Real data comes with gaps and errors. The rules to deal with them are in [SPEC.md](SPEC.md#clean-air-spec). The screenshots are above, under [Capturas](#capturas).

## Installation

On Windows:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

In this order:

```
python descargar.py
python guardar.py
python informe.py
```

`descargar.py` downloads the CSV, `guardar.py` validates it and stores it in `datos/aire.db`, and `informe.py` prints the averages and alerts and builds the page `public/index.html`, which Vercel publishes when it is pushed to the repository.

The page shows a thermometer per pollutant against the European Union daily limit, a summary for the city and the daily averages per station. The daily averages can be filtered by station. It is available in Spanish, Catalan and English and has a dark mode.

## Code

- `descargar.py`, `validar.py` and `guardar.py`: fetch, check and store the measurements.
- `calculos.py`: averages and alerts.
- `pagina.py`: the HTML.
- `constantes.py`: names, units and limits.

The portal's CSV only holds the last few days. The history builds up in the database every time the data is downloaded and stored.

The daily download runs on my own computer, with a scheduled task that runs `descargar.py`, `guardar.py`, `informe.py` and `subir.py`. The last one pushes the data to the repository and Vercel publishes the page. GitHub Actions is not used because the portal answers `403 Forbidden` to its servers.

## Tests

```
pytest
```

## Data

[Qualitat de l'aire](https://opendata-ajuntament.barcelona.cat/data/dataset/qualitat-aire-detall-bcn), Open Data BCN (Ajuntament de Barcelona), CC BY 4.0 licence.

## Problems I ran into

- **The portal blocks GitHub Actions.** The download worked on my computer and returned `403 Forbidden` from GitHub. Instead of working around the block, I scheduled it on my computer.
- **A unit that does not add up.** The portal's table says Black Carbon is in µg/m³, but its values cannot fit inside PM2.5. I show it in ng/m³ and explain why in the [spec](SPEC.md#clean-air-spec).
- **Undocumented codes.** I identified code 11 as PM1 using the Generalitat data. Code 901 only holds zeros, so I leave it out.
- **Data with gaps.** With fewer than 18 valid hours I do not calculate the daily average.

The design decisions are explained in [docs/adr](docs/adr) (in Spanish).
