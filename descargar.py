import os
import urllib.request

from dotenv import load_dotenv

CARPETA_DATOS = "datos"
RUTA_CSV = "datos/Qualitat_Aire_Detall.csv"

try:
    load_dotenv()
    url = os.getenv("CSV_URL")

    respuesta = urllib.request.urlopen(url, timeout=60)
    contenido = respuesta.read()
    respuesta.close()

    # Se escribe cuando ya está todo descargado, para no dejar un fichero a medias
    os.makedirs(CARPETA_DATOS, exist_ok=True)
    with open(RUTA_CSV, "wb") as fichero:
        fichero.write(contenido)

    print("CSV guardado en " + RUTA_CSV)
except Exception as error:
    print("No se ha podido descargar el fichero CSV.")
    print(error)
    raise SystemExit(1)
