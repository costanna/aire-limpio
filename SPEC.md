# Aire limpio: spec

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
- Automatización, CI y despliegue, que van después.
