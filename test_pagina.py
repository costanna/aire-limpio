from pagina import crear_pagina, crear_tabla_resumen, crear_termometros


def test_la_pagina_muestra_medias_y_avisos():
    medias = {("43", "8", "2026-01-05"): 9.5, ("<b>", "8", "2026-01-05"): None}
    avisos = [("43", "8", "2026-01-05", 3, 201.0)]

    pagina = crear_pagina(medias, avisos)

    assert '<data value="9.5">9,5</data> µg/m³' in pagina
    assert "sin media" in pagina
    assert '<data value="201.0">201,0</data>' in pagina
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


def test_el_resumen_muestra_el_ultimo_dia_y_el_mas_alto():
    medias = {
        ("4", "8", "2026-01-05"): 30.0,
        ("4", "8", "2026-01-06"): 10.0,
    }

    tabla = crear_tabla_resumen(medias)

    assert '<data value="10.0">10,0</data> µg/m³ (<time datetime="2026-01-06">6 de enero de 2026</time>)' in tabla
    assert '<data value="30.0">30,0</data> µg/m³ (<time datetime="2026-01-05">5 de enero de 2026</time>)' in tabla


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


def test_la_estacion_sale_con_su_nombre():
    pagina = crear_pagina({("004", "8", "2026-01-05"): 9.5}, [])

    assert "<td>Poblenou</td>" in pagina


def test_la_pagina_dice_hasta_cuando_llegan_los_datos():
    medias = {("004", "8", "2026-01-05"): 9.5, ("004", "8", "2026-01-07"): None}

    pagina = crear_pagina(medias, [])

    assert 'Datos hasta el</span> <time datetime="2026-01-07">' in pagina


def test_pm1_y_black_carbon_tienen_nombre_y_unidad():
    medias = {("043", "11", "2026-01-05"): 2.0, ("043", "22", "2026-01-05"): 356.0}

    pagina = crear_pagina(medias, [])

    assert "<td>PM1</td>" in pagina
    assert '<data value="356.0">356,0</data> ng/m³' in pagina


def test_el_filtro_tiene_cada_estacion_una_vez():
    medias = {("004", "8", "2026-01-05"): 1.0, ("004", "10", "2026-01-05"): 1.0, ("042", "8", "2026-01-05"): 1.0}

    pagina = crear_pagina(medias, [])

    assert pagina.count("<option>Poblenou</option>") == 1
    assert pagina.count("<option>Sants</option>") == 1
