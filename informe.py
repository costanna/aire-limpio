import sqlite3

RUTA_BD = "datos/aire.db"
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
