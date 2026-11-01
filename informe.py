from calculos import buscar_avisos, calcular_medias, leer_medidas
from constantes import RUTA_BD, RUTA_HTML
from pagina import crear_pagina, guardar_pagina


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
