def validar_fila(fila):
    medidas = []
    fecha = fila["ANY"] + "-" + fila["MES"].zfill(2) + "-" + fila["DIA"].zfill(2)

    for hora in range(1, 25):
        numero_hora = str(hora).zfill(2)
        texto_valor = fila["H" + numero_hora]
        validez = fila["V" + numero_hora]

        if texto_valor == "":
            continue
        if validez == "N":
            continue

        valor = float(texto_valor)
        if valor < 0:
            continue

        medida = {
            "estacion": fila["ESTACIO"],
            "contaminante": fila["CODI_CONTAMINANT"],
            "fecha": fecha,
            "hora": hora,
            "valor": valor,
        }
        medidas.append(medida)

    return medidas


def validar_filas(filas):
    medidas = []
    for fila in filas:
        medidas_de_la_fila = validar_fila(fila)
        medidas.extend(medidas_de_la_fila)
    return medidas
