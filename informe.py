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
MESES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]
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


def crear_fila_html(celdas, clase=""):
    fila = '<tr class="' + clase + '">'
    for celda in celdas:
        fila = fila + "<td>" + html.escape(str(celda)) + "</td>"
    return fila + "</tr>\n"


def escribir_fecha(fecha):
    anyo, mes, dia = fecha.split("-")
    return str(int(dia)) + " de " + MESES[int(mes) - 1] + " de " + anyo


def crear_tabla_del_dia(medias, fecha_mostrada):
    filas = ""
    hay_medias = False
    for dia, media in medias.items():
        estacion, contaminante, fecha = dia
        if fecha != fecha_mostrada:
            continue
        nombre = NOMBRES.get(contaminante, contaminante)
        if media is None:
            filas = filas + crear_fila_html([estacion, nombre, "sin media"], "vacia")
        else:
            hay_medias = True
            texto_media = str(round(media, 2)) + " " + UNIDADES.get(contaminante, "µg/m³")
            filas = filas + crear_fila_html([estacion, nombre, texto_media])

    tabla = "<table>\n<tr><th>Estación</th><th>Contaminante</th><th>Media</th></tr>\n"
    return tabla + filas + "</table>\n", hay_medias


# La media de la ciudad en un día es la media de las estaciones que tienen dato
def calcular_medias_de_ciudad(medias):
    valores = {}
    for dia, media in medias.items():
        estacion, contaminante, fecha = dia
        if media is None:
            continue
        if contaminante not in valores:
            valores[contaminante] = {}
        if fecha not in valores[contaminante]:
            valores[contaminante][fecha] = []
        valores[contaminante][fecha].append(media)

    medias_de_ciudad = {}
    for contaminante, valores_por_fecha in valores.items():
        medias_de_ciudad[contaminante] = {}
        for fecha, lista in valores_por_fecha.items():
            medias_de_ciudad[contaminante][fecha] = sum(lista) / len(lista)

    return medias_de_ciudad


def crear_tabla_resumen(medias):
    medias_de_ciudad = calcular_medias_de_ciudad(medias)
    tabla = "<table>\n<tr><th>Contaminante</th><th>Último día con datos</th><th>Día con la media más alta</th></tr>\n"

    for contaminante, medias_por_fecha in medias_de_ciudad.items():
        ultima_fecha = max(medias_por_fecha)
        fecha_maxima = max(medias_por_fecha, key=medias_por_fecha.get)
        unidad = UNIDADES.get(contaminante, "µg/m³")
        ultima = str(round(medias_por_fecha[ultima_fecha], 2)) + " " + unidad + " (" + escribir_fecha(ultima_fecha) + ")"
        maxima = str(round(medias_por_fecha[fecha_maxima], 2)) + " " + unidad + " (" + escribir_fecha(fecha_maxima) + ")"
        nombre = NOMBRES.get(contaminante, contaminante)
        tabla = tabla + crear_fila_html([nombre, ultima, maxima])

    return tabla + "</table>\n"


def crear_pagina(medias, avisos):
    fechas = []
    for estacion, contaminante, fecha in medias:
        if fecha not in fechas:
            fechas.append(fecha)
    fechas.sort(reverse=True)
    ultimas_fechas = fechas[:DIAS_EN_LA_PAGINA]

    # Solo se abre el día más reciente que tenga datos, porque el de hoy suele estar incompleto
    bloques = ""
    ya_hay_uno_abierto = False
    for fecha in ultimas_fechas:
        tabla, hay_medias = crear_tabla_del_dia(medias, fecha)
        abierto = ""
        if hay_medias and not ya_hay_uno_abierto:
            abierto = " open"
            ya_hay_uno_abierto = True
        bloques = bloques + "<details" + abierto + ">\n"
        bloques = bloques + '<summary><time datetime="' + fecha + '">' + escribir_fecha(fecha) + "</time></summary>\n"
        bloques = bloques + tabla + "</details>\n"

    texto_avisos = '<p class="sin-avisos">No hay ningún aviso.</p>\n'
    if len(avisos) > 0:
        texto_avisos = '<table class="avisos">\n<tr><th>Fecha</th><th>Estación</th><th>Hora</th><th>NO2 (µg/m³)</th></tr>\n'
        for estacion, contaminante, fecha, hora, valor in avisos:
            texto_avisos = texto_avisos + crear_fila_html([fecha, estacion, hora, valor])
        texto_avisos = texto_avisos + "</table>\n"

    pagina = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aire limpio: calidad del aire en Barcelona</title>
<link rel="stylesheet" href="estilo.css">
<script src="paginas.js" defer></script>
</head>
<body>
<header>
<p class="ciudad">Barcelona · estaciones de medición</p>
<h1>Aire limpio</h1>
<p>Lo que han medido las estaciones de la ciudad, hora a hora.</p>
</header>
<main>
<h2>Avisos de NO2</h2>
<p>Salta un aviso cuando una hora pasa de 200 µg/m³.</p>
"""
    pagina = pagina + texto_avisos
    pagina = pagina + "<h2>Resumen por contaminante</h2>\n"
    pagina = pagina + "<p>Media de todas las estaciones en el último día con datos, y el día más alto de todo el histórico.</p>\n"
    pagina = pagina + crear_tabla_resumen(medias)
    pagina = pagina + "<h2>Medias diarias</h2>\n"
    pagina = pagina + "<p>Últimos " + str(DIAS_EN_LA_PAGINA) + " días. Hacen falta al menos 18 horas válidas para calcular una media.</p>\n"
    pagina = pagina + bloques
    pagina = pagina + """</main>
<footer>
<p>Datos de <a href="https://opendata-ajuntament.barcelona.cat/data/dataset/qualitat-aire-detall-bcn">Open Data BCN</a> (Ajuntament de Barcelona), licencia CC BY 4.0.</p>
</footer>
</body>
</html>
"""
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
