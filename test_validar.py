from validar import validar_fila, validar_filas


def crear_fila():
    fila = {
        "ESTACIO": "043",
        "CODI_CONTAMINANT": "8",
        "ANY": "2026",
        "MES": "1",
        "DIA": "5",
    }
    for hora in range(1, 25):
        numero_hora = str(hora).zfill(2)
        fila["H" + numero_hora] = str(hora + 10)
        fila["V" + numero_hora] = "V"
    return fila


def test_cada_fila_da_24_medidas():
    medidas = validar_fila(crear_fila())

    assert len(medidas) == 24
    for posicion in range(24):
        hora = posicion + 1
        medida_esperada = {
            "estacion": "043",
            "contaminante": "8",
            "fecha": "2026-01-05",
            "hora": hora,
            "valor": float(hora + 10),
        }
        assert medidas[posicion] == medida_esperada


def test_se_juntan_las_medidas_de_todas_las_filas():
    medidas = validar_filas([crear_fila(), crear_fila()])

    assert len(medidas) == 48


def test_se_descarta_la_vacia():
    fila = crear_fila()
    fila["H03"] = ""

    medidas = validar_fila(fila)

    assert len(medidas) == 23
    for medida in medidas:
        assert medida["hora"] != 3


def test_se_descarta_la_marcada_con_n():
    fila = crear_fila()
    fila["V03"] = "N"

    medidas = validar_fila(fila)

    assert len(medidas) == 23
    for medida in medidas:
        assert medida["hora"] != 3


def test_se_descarta_la_negativa():
    fila = crear_fila()
    fila["H03"] = "-1"

    medidas = validar_fila(fila)

    assert len(medidas) == 23
    for medida in medidas:
        assert medida["hora"] != 3


def test_el_cero_es_valido():
    fila = crear_fila()
    fila["H03"] = "0"

    medidas = validar_fila(fila)

    assert len(medidas) == 24
    assert medidas[2]["valor"] == 0.0
