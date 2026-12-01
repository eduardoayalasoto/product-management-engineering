# Daily y gestión de impedimentos

Conduce un daily corto que mantenga al equipo sincronizado y saque a la luz los bloqueos a tiempo, con una ruta clara para resolverlos.
Úsalo cuando: conduzcas dailies dentro de un sprint, o un bloqueo lleve tiempo sin resolverse. Plantilla del registro: `/pm:work-system-setup` (registro de impedimentos).

## Formato (15 minutos como máximo)

Por persona, o por elemento del tablero de derecha a izquierda (primero el más cercano a terminarse):

1. Desde el último daily: qué avanzó.
2. Hoy: qué avanza y qué necesita.
3. Bloqueos: cualquier cosa que detenga o frene el trabajo, nombrada con el insumo que falta.

Reglas: el tablero es la agenda; la discusión que pase de un minuto se mueve a un seguimiento solo con las personas necesarias; el estatus es para el equipo, no para los gerentes. Cierra con la pregunta "¿Alguna tarea o bloqueo que aún no se haya mencionado?". Resultado: acuerdos, bloqueos nuevos y acciones registrados con responsable y fecha.

## Registro de impedimentos

Cada bloqueo recibe una fila en el registro de impedimentos el día en que se plantea: id, descripción, quién lo planteó, impacto (puntos o elemento en riesgo), responsable. El elemento del tablero recibe la marca de bloqueado. El registro se revisa en cada daily y las filas cerradas se conservan como historial.

## Escalera de escalamiento con temporizadores

| Peldaño | Quién | Disparador | Temporizador |
|---|---|---|---|
| 1 | El responsable del elemento intenta resolverlo | Se plantea el bloqueo | El mismo día hábil |
| 2 | El facilitador del sprint lo despeja (pregunta al equipo, a otros equipos, al proveedor) | No se resolvió para el siguiente daily | Un día hábil |
| 3 | Líder de proyecto | Sigue abierto tras el peldaño 2, o amenaza la meta del sprint | El mismo día del escalamiento; resolución objetivo en un día hábil |
| 4 | Patrocinador o comité directivo | Requiere una decisión o un recurso fuera de la autoridad del líder | Según el ritmo de gobierno (`/pm:client-governance`) |

Salta peldaños cuando el impacto sea severo: un bloqueo que detiene a todo el equipo, o un hito comprometido, va directo al líder de proyecto.

## Cómo y cuándo llega un bloqueo al líder de proyecto

Envía una nota corta, no un hilo: qué está bloqueado, desde cuándo, qué falta, quién puede proporcionarlo, qué se ha intentado, impacto si no se resuelve para cuándo, y la petición exacta ("por favor obtener X de Y para el Z"). Actualiza el registro: Estatus Escalado, Escalado a, Escalado el. El líder acusa recibo el mismo día y nombra un responsable y una hora.

## Cerrar el ciclo

1. El responsable confirma que el insumo llegó y que el elemento puede avanzar.
2. El facilitador quita la marca de bloqueado y avisa al equipo en el siguiente daily (o de inmediato si el equipo está esperando).
3. La fila del registro recibe Resuelto el, Estatus Resuelto y una resolución de una línea, incluido qué lo previene la próxima vez.
4. Si la causa es repetible (credenciales tardías, aprobaciones lentas), plantéala en la retro (`references/retro.md`) con una acción; si es un riesgo para sprints posteriores, agrégala al registro de riesgos (`/pm:risks`).
5. Los bloqueos que dejan de importar se marcan como Descartado con el motivo, nunca se borran.

## Atención a

- Bloqueos reportados dos veces sin fila en el registro.
- Elementos marcados más de un día sin escalamiento.
- Un daily que se vuelve un estatus para un solo oyente, o que se pasa del tiempo.

## Cómo saber que funcionó

- Cada bloqueo planteado en un daily tiene una fila en el registro con un responsable el mismo día.
- Ninguna fila se queda Abierta más allá de su temporizador sin una entrada de Escalado.
- Las filas Resueltas llevan una resolución y la fecha, y las causas repetidas aparecen en una acción de retro.
