import sqlite3

from informe import buscar_avisos, calcular_medias, calcular_medias_de_ciudad, crear_pagina, crear_tabla_resumen, crear_termometros, leer_medidas


def crear_medidas(numero_de_horas):
    medidas = []
    for hora in range(1, numero_de_horas + 1):
        medidas.append(("43", "8", "2026-01-05", hora, float(hora)))
    return medidas


def test_con_18_horas_hay_media():
    medias = calcular_medias(crear_medidas(18))

    # La media de los números del 1 al 18
    assert medias[("43", "8", "2026-01-05")] == 9.5


def test_con_17_horas_no_hay_media():
    medias = calcular_medias(crear_medidas(17))

    assert medias[("43", "8", "2026-01-05")] is None


def test_cada_estacion_contaminante_y_dia_tiene_su_media():
    medidas = []
    for hora in range(1, 19):
        medidas.append(("43", "8", "2026-01-05", hora, 10.0))
        medidas.append(("44", "8", "2026-01-05", hora, 20.0))
        medidas.append(("43", "7", "2026-01-05", hora, 30.0))
        medidas.append(("43", "8", "2026-01-06", hora, 40.0))

    medias = calcular_medias(medidas)

    assert medias == {
        ("43", "8", "2026-01-05"): 10.0,
        ("44", "8", "2026-01-05"): 20.0,
        ("43", "7", "2026-01-05"): 30.0,
        ("43", "8", "2026-01-06"): 40.0,
    }


def test_201_de_no2_avisa():
    medida = ("43", "8", "2026-01-05", 1, 201.0)

    assert buscar_avisos([medida]) == [medida]


def test_200_de_no2_no_avisa():
    medida = ("43", "8", "2026-01-05", 1, 200.0)

    assert buscar_avisos([medida]) == []


def test_otro_contaminante_no_avisa():
    medida = ("43", "7", "2026-01-05", 1, 500.0)

    assert buscar_avisos([medida]) == []


def test_se_leen_las_medidas_de_la_base_de_datos(tmp_path):
    ruta_bd = tmp_path / "aire.db"
    conexion = sqlite3.connect(ruta_bd)
    conexion.execute(
        "CREATE TABLE medidas (estacion TEXT, contaminante TEXT, fecha TEXT, hora INTEGER, valor REAL)"
    )
    conexion.execute("INSERT INTO medidas VALUES ('43', '8', '2026-01-05', 1, 201)")
    conexion.commit()
    conexion.close()

    medidas = leer_medidas(ruta_bd)

    assert medidas == [("43", "8", "2026-01-05", 1, 201.0)]


def test_los_codigos_internos_no_salen(tmp_path):
    ruta_bd = tmp_path / "aire.db"
    conexion = sqlite3.connect(ruta_bd)
    conexion.execute(
        "CREATE TABLE medidas (estacion TEXT, contaminante TEXT, fecha TEXT, hora INTEGER, valor REAL)"
    )
    for contaminante in ["8", "995", "996", "997", "998", "999"]:
        conexion.execute(
            "INSERT INTO medidas VALUES ('43', ?, '2026-01-05', 1, 10.0)", (contaminante,)
        )
    conexion.commit()
    conexion.close()

    medidas = leer_medidas(ruta_bd)

    contaminantes = []
    for medida in medidas:
        contaminantes.append(medida[1])
    assert contaminantes == ["8", "999"]


def test_la_pagina_muestra_medias_y_avisos():
    medias = {("43", "8", "2026-01-05"): 9.5, ("<b>", "8", "2026-01-05"): None}
    avisos = [("43", "8", "2026-01-05", 3, 201.0)]

    pagina = crear_pagina(medias, avisos)

    assert "9.5 µg/m³" in pagina
    assert "sin media" in pagina
    assert "201.0" in pagina
    assert "<b>" not in pagina


def test_la_pagina_solo_muestra_los_ultimos_7_dias():
    medias = {}
    for dia in range(1, 9):
        medias[("43", "8", "2026-01-0" + str(dia))] = 10.0

    pagina = crear_pagina(medias, [])

    assert "2026-01-08" in pagina
    assert "2026-01-02" in pagina
    assert '<summary><time datetime="2026-01-01"' not in pagina
    assert "No hay ningún aviso" in pagina


def test_la_media_de_ciudad_junta_las_estaciones_con_dato():
    medias = {
        ("4", "8", "2026-01-05"): 10.0,
        ("42", "8", "2026-01-05"): 20.0,
        ("43", "8", "2026-01-05"): None,
        ("4", "10", "2026-01-05"): 50.0,
    }

    medias_de_ciudad = calcular_medias_de_ciudad(medias)

    assert medias_de_ciudad == {"8": {"2026-01-05": 15.0}, "10": {"2026-01-05": 50.0}}


def test_el_resumen_muestra_el_ultimo_dia_y_el_mas_alto():
    medias = {
        ("4", "8", "2026-01-05"): 30.0,
        ("4", "8", "2026-01-06"): 10.0,
    }

    tabla = crear_tabla_resumen(medias)

    assert '10.0 µg/m³ (<time datetime="2026-01-06">6 de enero de 2026</time>)' in tabla
    assert '30.0 µg/m³ (<time datetime="2026-01-05">5 de enero de 2026</time>)' in tabla


def test_el_color_del_termometro_depende_del_limite():
    casos = [(25.0, "verde"), (26.0, "ambar"), (50.0, "ambar"), (51.0, "rojo")]

    for valor, color in casos:
        pagina = crear_termometros({("4", "8", "2026-01-05"): valor})

        assert "termometro " + color in pagina


def test_el_termometro_no_pasa_del_100_por_cien():
    pagina = crear_termometros({("4", "8", "2026-01-05"): 80.0})

    assert "height: 100%" in pagina


def test_sin_limite_diario_no_hay_termometro():
    pagina = crear_termometros({("4", "7", "2026-01-05"): 80.0})

    assert "<li" not in pagina
