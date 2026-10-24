import csv
import sqlite3

from guardar import guardar
from test_validar import crear_fila


def cargar(tmp_path, filas):
    ruta_csv = tmp_path / "medidas.csv"
    with open(ruta_csv, "w", encoding="utf-8-sig", newline="") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=filas[0].keys())
        escritor.writeheader()
        escritor.writerows(filas)

    guardar(ruta_csv, tmp_path / "aire.db")


def leer_medidas(tmp_path):
    conexion = sqlite3.connect(tmp_path / "aire.db")
    cursor = conexion.execute("SELECT estacion, contaminante, fecha, hora, valor FROM medidas")
    medidas = cursor.fetchall()
    conexion.close()
    return medidas


def crear_otras_filas():
    otra_estacion = crear_fila()
    otra_estacion["ESTACIO"] = "044"

    otro_contaminante = crear_fila()
    otro_contaminante["CODI_CONTAMINANT"] = "10"

    otro_dia = crear_fila()
    otro_dia["DIA"] = "6"

    return [otra_estacion, otro_contaminante, otro_dia]


def test_cargar_dos_veces_no_duplica(tmp_path):
    cargar(tmp_path, [crear_fila()])
    cargar(tmp_path, [crear_fila()])

    assert len(leer_medidas(tmp_path)) == 24


def test_el_valor_corregido_sustituye_al_viejo(tmp_path):
    cargar(tmp_path, [crear_fila()])
    fila = crear_fila()
    fila["H03"] = "99"
    cargar(tmp_path, [fila])

    medidas = leer_medidas(tmp_path)

    assert len(medidas) == 24
    assert ("043", "8", "2026-01-05", 3, 99.0) in medidas


def test_la_hora_que_pasa_a_n_se_borra(tmp_path):
    cargar(tmp_path, [crear_fila()] + crear_otras_filas())
    fila = crear_fila()
    fila["H03"] = ""
    fila["V03"] = "N"
    cargar(tmp_path, [fila])

    medidas = leer_medidas(tmp_path)

    assert len(medidas) == 95
    assert ("043", "8", "2026-01-05", 3, 13.0) not in medidas


def test_lo_que_no_viene_se_conserva(tmp_path):
    cargar(tmp_path, [crear_fila()])
    cargar(tmp_path, crear_otras_filas())

    medidas = leer_medidas(tmp_path)

    assert len(medidas) == 96
    assert ("043", "8", "2026-01-05", 3, 13.0) in medidas
