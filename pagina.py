import html
import os

from calculos import calcular_medias_de_ciudad
from constantes import DIAS_EN_LA_PAGINA, LIMITES_DIARIOS, MESES, NOMBRES, NOMBRES_ESTACIONES, UNIDADES


def crear_fila_html(celdas, clase=""):
    fila = '<tr class="' + clase + '">'
    for celda in celdas:
        fila = fila + "<td>" + html.escape(str(celda)) + "</td>"
    return fila + "</tr>\n"


def escribir_fecha(fecha):
    anyo, mes, dia = fecha.split("-")
    return str(int(dia)) + " de " + MESES[int(mes) - 1] + " de " + anyo


# El navegador usa el atributo datetime para escribir la fecha en cada idioma
def marcar_fecha(fecha):
    return '<time datetime="' + fecha + '">' + escribir_fecha(fecha) + "</time>"


# Igual que con las fechas, el navegador reescribe el número según el idioma
def marcar_numero(valor, decimales):
    numero = str(round(valor, decimales))
    return '<data value="' + numero + '">' + numero.replace(".", ",") + "</data>"


def crear_tabla_del_dia(medias, fecha_mostrada):
    filas = ""
    hay_medias = False
    for dia, media in medias.items():
        estacion, contaminante, fecha = dia
        if fecha != fecha_mostrada:
            continue
        nombre = NOMBRES.get(contaminante, contaminante)
        nombre_estacion = NOMBRES_ESTACIONES.get(estacion, estacion)
        if media is None:
            fila = crear_fila_html([nombre_estacion, nombre], "vacia")
            filas = filas + fila.replace("</tr>", '<td data-t="sinMedia">sin media</td></tr>')
        else:
            hay_medias = True
            texto_media = marcar_numero(media, 2) + " " + UNIDADES.get(contaminante, "µg/m³")
            filas = filas + "<tr><td>" + html.escape(nombre_estacion) + "</td>"
            filas = filas + "<td>" + nombre + "</td><td>" + texto_media + "</td></tr>\n"

    tabla = '<table>\n<tr><th data-t="estacion">Estación</th><th data-t="contaminante">Contaminante</th><th data-t="media">Media</th></tr>\n'
    return tabla + filas + "</table>\n", hay_medias


def crear_tabla_resumen(medias):
    medias_de_ciudad = calcular_medias_de_ciudad(medias)
    tabla = '<table>\n<tr><th data-t="contaminante">Contaminante</th><th data-t="ultimoDia">Último día con datos</th><th data-t="diaMaximo">Día con la media más alta</th></tr>\n'

    for contaminante, medias_por_fecha in medias_de_ciudad.items():
        ultima_fecha = max(medias_por_fecha)
        fecha_maxima = max(medias_por_fecha, key=medias_por_fecha.get)
        unidad = UNIDADES.get(contaminante, "µg/m³")
        ultima = marcar_numero(medias_por_fecha[ultima_fecha], 2) + " " + unidad
        maxima = marcar_numero(medias_por_fecha[fecha_maxima], 2) + " " + unidad
        nombre = NOMBRES.get(contaminante, contaminante)
        tabla = tabla + "<tr><td>" + nombre + "</td>"
        tabla = tabla + "<td>" + ultima + " (" + marcar_fecha(ultima_fecha) + ")</td>"
        tabla = tabla + "<td>" + maxima + " (" + marcar_fecha(fecha_maxima) + ")</td></tr>\n"

    return tabla + "</table>\n"


def elegir_color(valor, limite):
    if valor > limite:
        return "rojo"
    if valor > limite / 2:
        return "ambar"
    return "verde"


def crear_termometro(contaminante, valor, fecha):
    limite = LIMITES_DIARIOS[contaminante]
    nombre = NOMBRES[contaminante]
    unidad = UNIDADES.get(contaminante, "µg/m³")
    # El dibujo no puede pasar del 100 %, aunque la media supere el límite
    altura = min(100, round(valor / limite * 100))

    termometro = '<li class="termometro ' + elegir_color(valor, limite) + '">\n'
    termometro = termometro + "<h3>" + nombre + "</h3>\n"
    termometro = termometro + '<div class="tubo" aria-hidden="true"><div class="nivel" style="height: ' + str(altura) + '%"></div></div>\n'
    termometro = termometro + '<div class="bulbo" aria-hidden="true"></div>\n'
    termometro = termometro + '<p class="cifra">' + marcar_numero(valor, 1) + " <span>" + unidad + "</span></p>\n"
    termometro = termometro + '<p class="detalle"><span data-t="limite">Límite</span> ' + str(limite) + " · " + marcar_fecha(fecha) + "</p>\n"
    return termometro + "</li>\n"


def crear_termometros(medias):
    medias_de_ciudad = calcular_medias_de_ciudad(medias)
    termometros = '<ul class="termometros">\n'
    for contaminante in LIMITES_DIARIOS:
        if contaminante not in medias_de_ciudad:
            continue
        medias_por_fecha = medias_de_ciudad[contaminante]
        ultima_fecha = max(medias_por_fecha)
        valor = medias_por_fecha[ultima_fecha]
        termometros = termometros + crear_termometro(contaminante, valor, ultima_fecha)
    return termometros + "</ul>\n"


def crear_filtro(medias):
    nombres = []
    for estacion, contaminante, fecha in medias:
        nombre = NOMBRES_ESTACIONES.get(estacion, estacion)
        if nombre not in nombres:
            nombres.append(nombre)
    nombres.sort()

    filtro = '<p><label for="filtro-estacion" data-t="estacion">Estación</label>\n'
    filtro = filtro + '<select id="filtro-estacion">\n<option value="" data-t="todas">Todas</option>\n'
    for nombre in nombres:
        filtro = filtro + "<option>" + html.escape(nombre) + "</option>\n"
    return filtro + "</select></p>\n"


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
        bloques = bloques + "<summary>" + marcar_fecha(fecha) + "</summary>\n"
        bloques = bloques + tabla + "</details>\n"

    texto_avisos = '<p class="sin-avisos" data-t="sinAvisos">No hay ningún aviso.</p>\n'
    if len(avisos) > 0:
        texto_avisos = '<table class="avisos">\n<tr><th data-t="fecha">Fecha</th><th data-t="estacion">Estación</th><th data-t="hora">Hora</th><th>NO2 (µg/m³)</th></tr>\n'
        for estacion, contaminante, fecha, hora, valor in avisos:
            nombre_estacion = NOMBRES_ESTACIONES.get(estacion, estacion)
            texto_avisos = texto_avisos + "<tr><td>" + marcar_fecha(fecha) + "</td>"
            texto_avisos = texto_avisos + "<td>" + html.escape(nombre_estacion) + "</td>"
            texto_avisos = texto_avisos + "<td>" + str(hora) + "</td><td>" + marcar_numero(valor, 1) + "</td></tr>\n"
        texto_avisos = texto_avisos + "</table>\n"

    pagina = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aire limpio: calidad del aire en Barcelona</title>
<meta name="description" content="Medidas de las estaciones de Barcelona, con medias diarias y avisos de NO2.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://aire-limpio-tau.vercel.app/">
<meta property="og:title" content="Aire limpio: calidad del aire en Barcelona">
<meta property="og:description" content="Medidas de las estaciones de Barcelona, con medias diarias y avisos de NO2.">
<meta property="og:image" content="https://aire-limpio-tau.vercel.app/portada.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="estilo.css">
<script src="tema.js"></script>
<script src="paginas.js" defer></script>
<script src="idiomas.js" defer></script>
</head>
<body>
<header>
<div class="controles">
<button type="button" data-idioma="es">ES</button>
<button type="button" data-idioma="ca">CA</button>
<button type="button" data-idioma="en">EN</button>
<button type="button" id="boton-tema" data-t-etiqueta="tema" aria-label="Modo oscuro" title="Modo oscuro">
<svg class="icono-luna" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z"/></svg>
<svg class="icono-sol" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/></svg>
</button>
</div>
<p class="ciudad" data-t="ciudad">Barcelona · estaciones de medición</p>
<h1>Aire limpio</h1>
<p data-t="lema">Lo que han medido las estaciones de la ciudad, hora a hora.</p>
"""
    if len(fechas) > 0:
        pagina = pagina + '<p class="ciudad"><span data-t="datosHasta">Datos hasta el</span> ' + marcar_fecha(fechas[0]) + "</p>\n"
    pagina = pagina + "</header>\n<main>\n"
    pagina = pagina + '<section>\n<h2 data-t="ciudadHoy">La ciudad, último día con datos</h2>\n'
    pagina = pagina + crear_termometros(medias)
    pagina = pagina + '<p class="nota" data-t="notaTermometros">Cada termómetro se llena hasta el límite diario de la Unión Europea para 2030. Verde hasta la mitad, ámbar por encima y rojo si lo supera. Los colores son de esta página, no un índice oficial.</p>\n</section>\n'
    pagina = pagina + '<section>\n<h2 data-t="avisos">Avisos de NO2</h2>\n<p data-t="textoAvisos">Salta un aviso cuando una hora pasa de 200 µg/m³.</p>\n'
    pagina = pagina + texto_avisos + "</section>\n<section>\n"
    pagina = pagina + '<h2 data-t="resumen">Resumen por contaminante</h2>\n'
    pagina = pagina + '<p data-t="textoResumen">Media de todas las estaciones en el último día con datos, y el día más alto de todo el histórico.</p>\n'
    pagina = pagina + crear_tabla_resumen(medias)
    pagina = pagina + '</section>\n<section>\n<h2 data-t="medias">Medias diarias</h2>\n'
    pagina = pagina + '<p data-t="textoMedias">Últimos ' + str(DIAS_EN_LA_PAGINA) + " días. Hacen falta al menos 18 horas válidas para calcular una media.</p>\n"
    pagina = pagina + crear_filtro(medias)
    pagina = pagina + bloques
    pagina = pagina + """</section>
</main>
<footer>
<p><span data-t="datosDe">Datos de</span> <a href="https://opendata-ajuntament.barcelona.cat/data/dataset/qualitat-aire-detall-bcn">Open Data BCN</a> (Ajuntament de Barcelona), <span data-t="licencia">licencia</span> CC BY 4.0.</p>
<p><a href="https://annacosta-data.vercel.app">@costanna</a></p>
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
