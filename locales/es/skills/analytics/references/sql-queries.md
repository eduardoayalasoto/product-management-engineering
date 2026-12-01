# Consultas SQL

Convierte una pregunta de negocio en una consulta legible, correcta y segura, con los supuestos por escrito.

Úsalo cuando: escribas una consulta de reporte, explores una base de datos, traduzcas una pregunta como "usuarios que se registraron el mes pasado pero nunca terminaron el onboarding" o revises la consulta de otra persona.

## Primero la seguridad

- Solo lectura: únicamente sentencias select. Sin inserts, updates, deletes, drops ni cambios de esquema en el trabajo de análisis.
- Prefiere una réplica o un almacén de datos; limita las filas mientras exploras; estima el costo en tablas grandes antes de ejecutar.
- Privacidad: selecciona solo las columnas necesarias; agrega cuando sea posible; no vuelques identificadores personales en notas compartidas; aplica hash o elimina los identificadores al compartir.

## Paso 1: Entiende la pregunta

Identifica métricas, dimensiones, filtros, rango de tiempo y granularidad, agrupación, orden y la forma esperada del resultado. Si un término es ambiguo ("usuarios activos"), pide la definición exacta (`references/metric-definitions.md`).

## Paso 2: Conoce el esquema

Lee el DDL, la documentación o el diagrama que se proporcionen: tablas, columnas, tipos, llaves, relaciones, índices. Si no existe ninguno, pregunta qué dialecto de SQL se usa e infiere un modelo plausible a partir de convenciones comunes, y luego pide al usuario que lo confirme. No asumas funciones específicas de un proveedor; nombra el dialecto y anota dónde difiere la sintaxis (truncado de fechas, aritmética de fechas, manejo de cadenas y de arreglos).

## Paso 3: Escribe la consulta

- Usa expresiones de tabla comunes (CTE) en un orden legible en lugar de anidamientos profundos.
- Comenta la intención de cada paso poco obvio; los analistas la heredarán.
- Nombra las columnas con claridad; califica cada columna con el alias de su tabla.
- Maneja los casos límite: valores nulos, zonas horarias (indica la que se usa), filas duplicadas y multiplicación de filas por los joins, límites de fecha inclusivos frente a exclusivos, últimos periodos incompletos.
- Elige los tipos de join de forma deliberada (inner frente a left); cuenta las filas antes y después de los joins para detectar la multiplicación.
- Filtra temprano en columnas indexadas o particionadas; selecciona solo las columnas necesarias; evita funciones sobre las columnas filtradas que inutilicen los índices.

## Paso 4: Explica y verifica

Proporciona: dialecto, tablas usadas, la consulta, qué devuelve (columnas, grano de una fila, tamaño esperado), supuestos (esquema y lógica de negocio) y notas de rendimiento.

Valida: compara un total con una cifra conocida; revisa a mano algunos ids; confirma que el grano de la fila es único con un conteo frente a un conteo distinto; prueba primero en un rango de fechas pequeño.

## Patrones que vale la pena conservar

| Necesidad | Patrón |
|---|---|
| Usuarios activos diarios | Ids de usuario distintos por día de una tabla de eventos, con la definición de actividad en una CTE |
| Embudo | Una CTE por paso con llave por usuario, unidas con left join, con conteos por paso |
| Retención por cohorte | Fecha de cohorte por usuario, actividad por índice de periodo, conteo retenido / tamaño de la cohorte |
| Comparación de periodos | Funciones de ventana (lag) o un autojoin sobre fechas desplazadas |
| Top N por grupo | Posición dentro de la partición, filtrar por la posición |
| Último registro por entidad | Número de fila sobre una partición ordenada por marca de tiempo descendente |

## Plantilla de resultado

```
## Consulta SQL: [qué hace]   Dialecto: [..]   Tablas: [..]
[consulta con comentarios]
Devuelve: [columnas, grano, tamaño esperado]
Supuestos: [esquema, lógica de negocio]
Notas: [rendimiento, casos límite manejados o señalados]
```

Ofrece adaptarla (filtros, agrupación, rango), escribir una consulta complementaria o dar otro dialecto si no estás seguro de cuál se usa.

## Cómo saber que funcionó

- La consulta es de solo lectura, está comentada y declara el dialecto y los supuestos.
- El grano de la fila se declara y se verifica (el conteo es igual al conteo distinto de la llave).
- Un total de control o una revisión puntual confirma el resultado.
