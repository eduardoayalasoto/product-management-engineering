# Auditoría de rendimiento (estática)

Propósito: encontrar lo que no escalará a medida que crezcan los datos y el tráfico, leyendo código y consultas. El trabajo construido con datos de muestra suele funcionar solo con datos de muestra. Ordena los arreglos por esfuerzo e impacto.

Úsalo cuando: una versión propone una pasada de rendimiento, las listas o tableros se sienten lentos, o las tablas están por crecer un orden de magnitud. El alcance y las reglas compartidas con la auditoría de seguridad están en `references/static-audit.md`. Es una revisión estática, no una prueba de carga.

## 1. Consultas repetidas y cascadas de solicitudes

Busca consultas o fetches repetidos por fila y llamadas independientes que se esperan una tras otra. Revisa los bucles y las rutas de renderizado por elemento: una vista de lista puede ejecutar una consulta para la lista y una más por cada elemento. Señala las cadenas secuenciales que podrían agruparse en lote, unirse o ejecutarse en paralelo, y las lecturas sin límite (sin tope ni paginación) que alimentan pantallas paginadas. Recomienda el join, la consulta por lotes o la paralelización específica que elimina el bucle.

## 2. Exceso de datos en las vistas

Busca campos y cargas que las vistas de lista o tablero nunca usan: consultas amplias de "seleccionar todo", paginación ausente, falta de carga diferida, cargas redundantes. Sugiere el conjunto mínimo de campos por componente o ruta. Identifica los campos de base de datos que el front end nunca lee.

## 3. Índices ausentes o ineficientes

Para las consultas, filtros y llamadas remotas usados en vistas de producción, revisa las condiciones de ordenamiento, filtro y join en tablas grandes y endpoints calientes. Da la definición específica del índice (columnas, orden), no "agrega un índice".

## 4. Oportunidades de caché

Busca las rutas llamadas con frecuencia que devuelven datos estáticos o que cambian poco, e indica dónde ayuda la caché en front end o back end. Propón una caché solo con su regla de invalidación; cachear sin una arriesga un bug de corrección.

## 5. Refuta antes de reportar

Conserva un hallazgo solo con evidencia en una ubicación específica, después de intentar desmentirlo:

- Antes de señalar un campo sin uso, busca acceso dinámico que lo consuma de forma invisible: llaves calculadas, spreads de objetos hacia componentes, serializadores, rutas de exportación.
- Antes de señalar un índice ausente, revisa el esquema y las migraciones; las llaves primarias y únicas ya están indexadas.
- Antes de proponer una caché, cita por qué la ruta es caliente (se renderiza en cada carga de página, se llama en un bucle, la consultan bots). Cachear una ruta fría agrega riesgo sin beneficio.

## Verificaciones universales (cualquier tipo de software)

- **Trabajo repetido:** escaneo, parseo, serialización o E/S que se realiza de nuevo donde bastaría una pasada o reutilizar.
- **Relaciones de crecimiento:** cómo escala el uso de recursos con el tamaño de la entrada, la concurrencia y el tiempo transcurrido. El crecimiento superlineal es el hallazgo, no el factor constante.
- **Retención:** colas, buffers y cachés sin límite, desalojo ni contrapresión.
- **Copias y conversiones** entre representaciones en una ruta caliente.
- **Serialización y contención:** alcance y duración de los locks, cuellos de botella únicos, trabajo retenido dentro de una sección crítica.
- **Amplificación:** reintentos, polling y fan-out que multiplican una solicitud en muchas, verificados bajo falla, no bajo éxito.

Un hallazgo de rendimiento necesita las tres condiciones: una carga alcanzable (tamaño de entrada, tasa o concurrencia que el sistema realmente encontrará), un costo de recursos o una relación de crecimiento, y una consecuencia material (latencia que los usuarios sienten, un costo que se paga, un límite alcanzado, una falla). Sin una carga, un bucle anidado o una caché ausente es una observación, no un defecto. Un bucle sobre una colección con un tope duro de cuatro no es un hallazgo. Etiqueta cada resultado como medido o deducido; nunca inventes un tiempo.

## Formato del hallazgo

```
[View, route or table]:
  Finding: what is slow or wasteful
  Evidence: location - the query, loop or fetch
  Recommendation: join or batch, field set, index definition, cache with invalidation
  Effort: Low | Medium | High
  Priority: Low | Medium | High
  Expected effect: directional (payload size, query count, load time)
```

Ordena por impacto por esfuerzo: un índice ausente en una tabla caliente suele valer más que diez microoptimizaciones. Termina con lo que ya es eficiente y lo que requiere perfilado en ejecución para confirmarse. No señales ineficiencia teórica sin un camino de crecimiento.

## Cómo saber que funcionó

- Cada hallazgo cita la consulta, el bucle o el fetch en una ubicación vigente y una carga alcanzable.
- Cada índice propuesto se contrastó con el esquema existente.
- Cada caché viene con su regla de invalidación y evidencia de que la ruta es caliente.
- El reporte termina con lo que es eficiente y lo que necesita perfilado.
