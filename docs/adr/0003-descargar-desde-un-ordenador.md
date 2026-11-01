# 3. Descargar los datos desde un ordenador propio

## Contexto

La primera idea era un workflow diario de GitHub Actions. El portal respondió `403 Forbidden` a sus servidores, mientras que la misma descarga funcionaba desde un ordenador propio.

## Decisión

Descargar con una tarea programada diaria en el ordenador y no intentar saltarse el bloqueo.

## Consecuencias

- El ordenador tiene que encenderse cada pocos días o quedarán huecos.
- La misma tarea sube la base de datos y la página al repositorio una vez al día, y Vercel la publica.
- GitHub Actions se usa solo para los tests.
