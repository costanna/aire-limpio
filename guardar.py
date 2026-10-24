import csv
import sqlite3

from validar import buscar_horas_con_n, validar_fila

RUTA_CSV = "datos/Qualitat_Aire_Detall.csv"
RUTA_BD = "datos/aire.db"


def guardar(ruta_csv, ruta_bd):
    conexion = None
    try:
        with open(ruta_csv, encoding="utf-8-sig", newline="") as fichero:
            filas = list(csv.DictReader(fichero))

        conexion = sqlite3.connect(ruta_bd)
        conexion.execute(
            "CREATE TABLE IF NOT EXISTS medidas ("
            "estacion TEXT, contaminante TEXT, fecha TEXT, hora INTEGER, valor REAL, "
            "PRIMARY KEY (estacion, contaminante, fecha, hora))"
        )

        for fila in filas:
            for clave in buscar_horas_con_n(fila):
                conexion.execute(
                    "DELETE FROM medidas "
                    "WHERE estacion = ? AND contaminante = ? AND fecha = ? AND hora = ?",
                    clave,
                )

            for medida in validar_fila(fila):
                conexion.execute(
                    "INSERT OR REPLACE INTO medidas (estacion, contaminante, fecha, hora, valor) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (
                        medida["estacion"],
                        medida["contaminante"],
                        medida["fecha"],
                        medida["hora"],
                        medida["valor"],
                    ),
                )

        # Un solo commit para no dejar una carga a medias
        conexion.commit()
    except Exception:
        print("No se han podido guardar las medidas.")
        raise SystemExit(1)
    finally:
        if conexion is not None:
            conexion.close()


if __name__ == "__main__":
    guardar(RUTA_CSV, RUTA_BD)
    print("Medidas guardadas en " + RUTA_BD)
