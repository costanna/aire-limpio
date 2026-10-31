# 3. Descargar los datos desde un ordenador propio

## Contexto

La primera idea era un workflow diario de GitHub Actions. El portal respondió `403 Forbidden` a sus servidores, mientras que la misma descarga funcionaba desde un ordenador propio.

## Decisión

Descargar con una tarea programada diaria en el ordenador y no intentar saltarse el bloqueo.

## Consecuencias

- El ordenador tiene que encenderse cada pocos días o quedarán huecos.
- La base de datos del repositorio solo se actualiza cuando se sube a mano.
- GitHub Actions se usa solo para los tests.
