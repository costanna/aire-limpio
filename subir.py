import subprocess

FICHEROS = ["datos/aire.db", "public/index.html"]

try:
    subprocess.run(["git", "add"] + FICHEROS, check=True)
    comparacion = subprocess.run(["git", "diff", "--cached", "--quiet", "--"] + FICHEROS)
    # git diff devuelve 1 cuando hay cambios
    if comparacion.returncode == 1:
        subprocess.run(["git", "commit", "-m", "Actualizar los datos", "--"] + FICHEROS, check=True)
    subprocess.run(["git", "push"], check=True)
except Exception:
    print("No se han podido subir los datos.")
    raise SystemExit(1)
