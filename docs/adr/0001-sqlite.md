# 1. Guardar las medidas en SQLite

## Contexto

El CSV del portal solo trae los últimos días, así que el histórico hay que guardarlo aparte.

## Decisión

Usar SQLite, en el fichero `datos/aire.db`, con clave estación + contaminante + fecha + hora.

## Consecuencias

- No hace falta servidor ni instalar nada: `sqlite3` viene con Python.
- La clave evita duplicados.
- La base de datos está en el repositorio, que crecerá cada vez que se suba.
- Si hubiera varios programas escribiendo a la vez, habría que cambiar de base de datos.
