# 2. Borrar las horas que pasan a no válidas

## Contexto

Una hora guardada como válida puede llegar marcada con `N` en una descarga posterior.

## Decisión

Borrarla de la base de datos.

## Consecuencias

- No quedan en las medias valores que el portal ya no da por buenos.
- Se pierde el valor anterior.
- Si la hora llega vacía o negativa pero sin `N`, se conserva el valor antiguo.
