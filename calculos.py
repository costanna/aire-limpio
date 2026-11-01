import sqlite3

from constantes import CODIGO_NO2, CODIGOS_INTERNOS, LIMITE_NO2, MINIMO_HORAS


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
