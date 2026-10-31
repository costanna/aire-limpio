import html
import os
import sqlite3

RUTA_BD = "datos/aire.db"
RUTA_HTML = "public/index.html"
DIAS_EN_LA_PAGINA = 7
NOMBRES = {
    "1": "SO2",
    "6": "CO",
    "7": "NO",
    "8": "NO2",
    "9": "PM2.5",
    "10": "PM10",
    "12": "NOx",
    "14": "O3",
    "22": "Black Carbon",
    "101": "SO2*",
    "106": "CO*",
    "107": "NO*",
    "108": "NO2*",
    "109": "PM2.5*",
    "110": "PM10*",
    "112": "NOx*",
    "114": "O3*",
    "999": "Black Carbon de biomasa",
}
UNIDADES = {"6": "mg/m³", "106": "mg/m³", "999": "%"}
MINIMO_HORAS = 18
CODIGO_NO2 = "8"
LIMITE_NO2 = 200
# Medidas internas de los aparatos, no son contaminantes
CODIGOS_INTERNOS = ["995", "996", "997", "998"]


def leer_medidas(ruta_bd):
    conexion = sqlite3.connect(ruta_bd)
    cursor = conexion.execute(
        "SELECT estacion, contaminante, fecha, hora, valor FROM medidas "
        "ORDER BY estacion, contaminante, fecha, hora"
    )
    todas = cursor.fetchall()
    conexion.close()

    medidas = []
    for medida in todas:
        contaminante = medida[1]
        if contaminante not in CODIGOS_INTERNOS:
            medidas.append(medida)
    return medidas


# Los días con pocas horas quedan con None, que significa sin media
def calcular_medias(medidas):
    valores_por_dia = {}
    for estacion, contaminante, fecha, hora, valor in medidas:
        dia = (estacion, contaminante, fecha)
        if dia not in valores_por_dia:
            valores_por_dia[dia] = []
        valores_por_dia[dia].append(valor)

    medias = {}
    for dia, valores in valores_por_dia.items():
        if len(valores) >= MINIMO_HORAS:
            medias[dia] = sum(valores) / len(valores)
        else:
            medias[dia] = None

    return medias


def buscar_avisos(medidas):
    avisos = []
    for medida in medidas:
        contaminante = medida[1]
        valor = medida[4]
        if contaminante == CODIGO_NO2 and valor > LIMITE_NO2:
            avisos.append(medida)
    return avisos


def crear_fila_html(celdas):
    fila = "<tr>"
    for celda in celdas:
        fila = fila + "<td>" + html.escape(str(celda)) + "</td>"
    return fila + "</tr>\n"


def crear_pagina(medias, avisos):
    fechas = []
    for estacion, contaminante, fecha in medias:
        if fecha not in fechas:
            fechas.append(fecha)
    fechas.sort(reverse=True)
    ultimas_fechas = fechas[:DIAS_EN_LA_PAGINA]

    filas_medias = ""
    for fecha_mostrada in ultimas_fechas:
        for dia, media in medias.items():
            estacion, contaminante, fecha = dia
            if fecha != fecha_mostrada:
                continue
            texto_media = "sin media"
            if media is not None:
                texto_media = str(round(media, 2)) + " " + UNIDADES.get(contaminante, "µg/m³")
            nombre = NOMBRES.get(contaminante, contaminante)
            filas_medias = filas_medias + crear_fila_html([fecha, estacion, nombre, texto_media])

    texto_avisos = "<p>No hay ningún aviso.</p>\n"
    if len(avisos) > 0:
        texto_avisos = "<table>\n<tr><th>Fecha</th><th>Estación</th><th>Hora</th><th>NO2 (µg/m³)</th></tr>\n"
        for estacion, contaminante, fecha, hora, valor in avisos:
            texto_avisos = texto_avisos + crear_fila_html([fecha, estacion, hora, valor])
        texto_avisos = texto_avisos + "</table>\n"

    pagina = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aire limpio: calidad del aire en Barcelona</title>
<style>
body { font-family: sans-serif; max-width: 45rem; margin: 2rem auto; padding: 0 1rem; }
table { border-collapse: collapse; width: 100%; }
th, td { border-bottom: 1px solid #ccc; padding: 0.3rem; text-align: left; }
</style>
</head>
<body>
<h1>Calidad del aire en Barcelona</h1>
<p>Datos de Open Data BCN (Ajuntament de Barcelona), licencia CC BY 4.0.</p>
<h2>Avisos de NO2 (más de 200 µg/m³ en una hora)</h2>
"""
    pagina = pagina + texto_avisos
    pagina = pagina + "<h2>Medias diarias de los últimos " + str(DIAS_EN_LA_PAGINA) + " días</h2>\n"
    pagina = pagina + "<table>\n<tr><th>Fecha</th><th>Estación</th><th>Contaminante</th><th>Media</th></tr>\n"
    pagina = pagina + filas_medias
    pagina = pagina + "</table>\n</body>\n</html>\n"
    return pagina


def guardar_pagina(pagina, ruta_html):
    try:
        os.makedirs(os.path.dirname(ruta_html), exist_ok=True)
        with open(ruta_html, "w", encoding="utf-8") as fichero:
            fichero.write(pagina)
    except Exception:
        print("No se ha podido guardar la página.")
        raise SystemExit(1)


if __name__ == "__main__":
    medidas = leer_medidas(RUTA_BD)
    medias = calcular_medias(medidas)
    avisos = buscar_avisos(medidas)

    print("Medias diarias")
    dias_con_media = 0
    dias_sin_media = 0
    for dia, media in medias.items():
        estacion, contaminante, fecha = dia
        texto = "Estación " + estacion + ", contaminante " + contaminante + ", " + fecha + ": "
        if media is None:
            dias_sin_media = dias_sin_media + 1
            print(texto + "sin media")
        else:
            dias_con_media = dias_con_media + 1
            print(texto + str(round(media, 2)))

    print()
    print("Avisos de NO2")
    for estacion, contaminante, fecha, hora, valor in avisos:
        print("Estación " + estacion + ", " + fecha + ", hora " + str(hora) + ": " + str(valor) + " µg/m³")

    print()
    print("Días con media: " + str(dias_con_media))
    print("Días sin media: " + str(dias_sin_media))
    print("Avisos: " + str(len(avisos)))

    guardar_pagina(crear_pagina(medias, avisos), RUTA_HTML)
