# Aire limpio

Demo: https://aire-limpio-tau.vercel.app

Proyecto en Python con los datos abiertos de calidad del aire de Barcelona. Descarga las medidas por hora, descarta las que no valen, guarda las buenas en SQLite y saca las medias diarias y los avisos de NO2.

Los datos reales vienen con huecos y errores. Las reglas para tratarlos están en [SPEC.md](SPEC.md).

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

La página muestra un termómetro por contaminante frente al límite diario de la Unión Europea, un resumen de la ciudad y las medias diarias por estación. Está en castellano, catalán e inglés y tiene modo oscuro.

## Código

- `descargar.py`, `validar.py` y `guardar.py`: traen, comprueban y guardan las medidas.
- `calculos.py`: medias y avisos.
- `pagina.py`: el HTML.
- `constantes.py`: nombres, unidades y límites.

El CSV del portal solo trae los últimos días. El histórico se va acumulando en la base de datos cada vez que se descarga y se guarda.

La descarga diaria se hace desde un ordenador propio, con una tarea programada que ejecuta `descargar.py`, `guardar.py` e `informe.py`. No se usa GitHub Actions porque el portal responde `403 Forbidden` a sus servidores.

## Tests

```
pytest
```

## Datos

[Qualitat de l'aire](https://opendata-ajuntament.barcelona.cat/data/dataset/qualitat-aire-detall-bcn), Open Data BCN (Ajuntament de Barcelona), licencia CC BY 4.0.

## Para darlo por terminado

- [x] Desplegado con datos de demo y se puede probar en un minuto
- [x] Reglas escritas en una spec dentro del repo
- [x] Cada regla tiene al menos un test que falla si se rompe
- [x] CI en verde en `main`
- [x] README claro, con enlace a la demo
- [x] Dos o tres decisiones explicadas en [docs/adr](docs/adr)
