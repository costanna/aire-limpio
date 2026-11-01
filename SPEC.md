# Aire limpio: spec

[English version](#clean-air-spec)

## Datos

Fichero `Qualitat_Aire_Detall.csv` del portal [Open Data BCN](https://opendata-ajuntament.barcelona.cat/data/dataset/qualitat-aire-detall-bcn) (licencia CC BY 4.0).

Cada fila es un día, una estación (`ESTACIO`) y un contaminante (`CODI_CONTAMINANT`). Trae 24 pares de columnas: el valor (`H01` a `H24`) y su validez (`V01` a `V24`).

## Reglas

1. Cada fila se convierte en 24 medidas, una por hora.
2. Se descarta la medida vacía, marcada con `N` o negativa.
3. Si llega dos veces la misma estación, contaminante, día y hora, se guarda una sola con el último valor. Si una hora ya guardada llega marcada con `N` en otra carga, se borra.
4. La media diaria se calcula solo si hay al menos 18 horas válidas (75 %). Con menos, el día queda sin media.
5. Hay aviso cuando el NO2 (código 8) pasa de 200 µg/m³ en una hora. 200 justos no genera aviso.
6. El informe no incluye los códigos 995 a 998, que son medidas internas de los aparatos, ni el 901, que no está documentado y solo trae ceros.
7. Por cada contaminante, la media de la ciudad en un día es la media de las estaciones que tienen media ese día. Se muestra la del último día con datos y la del día más alto del histórico.
8. La página dibuja un termómetro para NO2, PM10, PM2.5, SO2 y CO con la media de la ciudad del último día con datos, frente al límite diario de la Directiva (UE) 2024/2881 para 2030 (50, 45, 25 y 50 µg/m³, y 4 mg/m³). Verde hasta la mitad del límite, ámbar por encima y rojo si lo supera.

El límite de la regla 5 es el valor horario de NO2 de la Unión Europea ([Directiva (UE) 2024/2881](https://eur-lex.europa.eu/eli/dir/2024/2881/oj)). La directiva permite superarlo unas pocas veces al año; aquí se avisa cada vez.

## Códigos y unidades

- El código 11 no está en la tabla de contaminantes de Barcelona. Es PM1, según los [datos de la Generalitat](https://analisi.transparenciacatalunya.cat/resource/tasf-thgu.json), que usan la misma numeración.
- El Black Carbon (código 22) se muestra en ng/m³, aunque la tabla de Barcelona dice µg/m³. Sus valores (cientos) no caben dentro de las PM2.5, que miden unos pocos µg/m³. Es una deducción, no un dato confirmado por el portal.

## Fuera de alcance por ahora

- Otros avisos además del de NO2.

---

# Clean air: spec

[Versión en castellano](#aire-limpio-spec)

## Data

File `Qualitat_Aire_Detall.csv` from the [Open Data BCN](https://opendata-ajuntament.barcelona.cat/data/dataset/qualitat-aire-detall-bcn) portal (CC BY 4.0 licence).

Each row is one day, one station (`ESTACIO`) and one pollutant (`CODI_CONTAMINANT`). It has 24 pairs of columns: the value (`H01` to `H24`) and its validity (`V01` to `V24`).

## Rules

1. Each row becomes 24 measurements, one per hour.
2. A measurement that is empty, flagged `N` or negative is discarded.
3. If the same station, pollutant, day and hour arrives twice, only one is stored, with the latest value. If an hour already stored arrives flagged `N` in a later load, it is deleted.
4. The daily average is only calculated with at least 18 valid hours (75 %). With fewer, the day has no average.
5. There is an alert when NO2 (code 8) goes over 200 µg/m³ in one hour. Exactly 200 raises no alert.
6. The report leaves out codes 995 to 998, which are internal instrument readings, and 901, which is undocumented and only holds zeros.
7. For each pollutant, the city average on a day is the average of the stations that have an average that day. The page shows the latest day with data and the highest day on record.
8. The page draws a thermometer for NO2, PM10, PM2.5, SO2 and CO with the city average of the latest day with data, against the daily limit of Directive (EU) 2024/2881 for 2030 (50, 45, 25 and 50 µg/m³, and 4 mg/m³). Green up to half the limit, amber above that and red if it goes over.

The limit in rule 5 is the European Union hourly value for NO2 ([Directive (EU) 2024/2881](https://eur-lex.europa.eu/eli/dir/2024/2881/oj)). The directive allows it to be exceeded a few times a year; here an alert is raised every time.

## Codes and units

- Code 11 is not in Barcelona's pollutant table. It is PM1, according to the [Generalitat data](https://analisi.transparenciacatalunya.cat/resource/tasf-thgu.json), which uses the same numbering.
- Black Carbon (code 22) is shown in ng/m³, although Barcelona's table says µg/m³. Its values (hundreds) cannot fit inside PM2.5, which measures a few µg/m³. This is a deduction, not something the portal has confirmed.

## Out of scope for now

- Alerts other than the NO2 one.
