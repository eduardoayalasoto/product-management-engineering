# Revisión posterior al lanzamiento

Propósito: después del lanzamiento, comparar lo que pasó con lo que se prometió, decidir qué conservar, corregir, cambiar o detener, y capturar lecciones que apliquen más allá de este producto.

Úsala cuando: llega la fecha de revisión acordada después de un lanzamiento (comúnmente de dos a cuatro semanas, y de nuevo en un horizonte más largo), cierra un hito o el producto se entrega. Las métricas que lee están definidas en `references/adoption-and-launch-metrics.md`.

## Antes de la revisión

1. Fija la fecha en el lanzamiento y ponla en el plan (`/pm:cadence`).
2. Reúne: los criterios de éxito y umbrales, las lecturas de las métricas y su tendencia, el registro de incidentes, los contactos de soporte y sus temas, la retroalimentación recibida, el plan de lanzamiento y lo que realmente ocurrió el día del lanzamiento, los riesgos y dependencias abiertos, y el pre-mortem si se hizo uno (`/pm:risks`).
3. Recoge aportes de usuarios, soporte, operaciones y el equipo, de forma anónima donde importe la franqueza (`/pm:cadence`).
4. Habla con las personas que no lo adoptaron.

## Agenda

| Sección | Pregunta |
|---|---|
| Promesa frente a resultado | ¿Qué criterios se cumplieron, cuáles no, por cuánto? ¿Qué umbrales se cruzaron y qué acción disparó cada uno? |
| Adopción | ¿Quién lo usa, quién no y por qué? ¿Dónde se fuga el embudo? |
| Calidad y operación | Incidentes, causas, tiempo de resolución; carga de soporte y motivos principales; frescura de los datos |
| Entrega | ¿Qué entregamos frente a lo planeado; qué se retrasó y por qué (causa antes que impacto)? |
| Riesgos | ¿Qué riesgos del lanzamiento se materializaron? ¿Cuáles se nos pasaron? ¿Qué tigres de papel eran tigres de verdad? |
| Interesados | ¿Qué dijo cada grupo; qué nos sorprendió? (`/pm:stakeholders`) |
| Costo y esfuerzo | Esfuerzo real, costo y carga de soporte frente a lo estimado |
| Decisiones | ¿Conservar, mejorar, extender, pausar o retirar? |

## Reglas para la discusión

- Primero la evidencia: números con definiciones, citas con fuentes, incidentes con horas. Marca las opiniones como opiniones.
- Sin culpas: analiza el sistema y las decisiones con la información disponible en su momento, no a las personas.
- Separa lo que no se sabía de lo que se ignoró.
- Distingue un problema de lanzamiento (ejecución) de un problema de producto (valor).
- Registra los desacuerdos y los datos que los resolverían.

## Resultado

```
## Revisión posterior al lanzamiento: [producto] - [fecha]

### Veredicto
Cumplió / cumplió en parte / no cumplió los criterios de éxito - una línea cada uno, con el número y el umbral.

### Qué funcionó y qué no
Listas basadas en evidencia.

### Decisiones
Conservar, mejorar, extender, pausar o retirar - dueño y fecha.

### Acciones
| Acción | Dueño | Fecha | Señal de que funcionó |

### Cambios al backlog
Elementos nuevos, repriorizados, eliminados (`/pm:definition`).

### Registros
Riesgos cerrados o nuevos; dependencias; decisiones registradas (`/pm:records`).

### Lecciones
Cada una como: situación, qué pasó, qué hacer la próxima vez, dónde vivirá.
```

## Convertir las lecciones en cambio

Una lección que se queda en minutas se pierde. Decide para cada una a dónde va: el plan o backlog, una lista de verificación, una plantilla, el perfil del proyecto o una skill. La automatización le gana a la prosa donde una verificación pueda sostener la corrección (`/pm:cadence`, el método de retro a mejora). Registra el comprobante: fecha y qué pasó. Las lecciones que aplican a otros productos salen de la carpeta de este producto hacia una guía compartida.

## Comunica el resultado

Comparte un resumen breve con los interesados a quienes se les prometieron resultados: titular, veredicto, qué cambia y la fecha de la próxima revisión (`/pm:stakeholders`). Los borradores esperan aprobación. Si el producto continúa, actualiza las definiciones de operación y soporte (`/pm:measure-operate`); si se retira, sigue `references/end-of-life.md`.

## Cómo saber que funcionó

- Cada criterio de éxito tiene un veredicto con su número y umbral.
- Las acciones tienen dueños, fechas y señales, y las decisiones están registradas en el registro de decisiones.
- Cada lección nombra dónde vivirá y no se queda solo en las minutas.
- Se fijó la fecha de la próxima revisión, o se registró el cierre del producto.
