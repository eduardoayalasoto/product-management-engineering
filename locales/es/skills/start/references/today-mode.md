# Modo hoy

Lo que corre `/pm:start today`. El PM abre el día: te pregunta qué quieres hacer o, si no lo sabes, te dice qué hacer. Lee el estado real, propone y no escribe nada hasta que lo apruebes.

Úsalo cuando: empiezas una sesión de trabajo y preguntas "¿qué hago hoy?", "¿qué sigue?", o respondes "no sé".

## Pasos

1. **Resuelve el perfil** y carga lo que carga el paso 1 de `references/diagnostic-mode.md`. Corre `pm_diagnose` (o lee los registros). Lee `.pm/today.md` (la bitácora del día) para ver qué se planeó y quedó abierto ayer.
2. **Haz una sola pregunta, una vez**: "¿Qué quieres hacer hoy?" Si el usuario responde, toma la respuesta como la meta y pasa al paso 4. Si no tiene respuesta, o dice "dime tú", pasa al paso 3. Nunca hagas más preguntas que esta antes de proponer.
3. **Arma el día con evidencia**, en este orden de prioridad:
   1. Bloqueos e impedimentos que frenan a otros (`/pm:scrum`, registro de impedimentos).
   2. Lo vencido o que vence hoy: riesgos, dependencias, decisiones pendientes, reportes por entregar.
   3. El siguiente elemento de la cola que se puede ejecutar (`/pm:orchestration`, `queue_next`).
   4. El siguiente hito de la ruta crítica.
   5. Mantenimiento: inbox con más de una semana, filas del índice sin revisar (`/pm:folders`, `audit`).
4. **Propón el día**: máximo **tres** elementos, cada uno con la skill que lo resuelve, el resultado esperado, una estimación en bloques de tiempo y por qué ahora. Agrega una línea con lo que deliberadamente no se hace hoy y por qué.
5. **Espera la aprobación**, y luego ejecuta el primer elemento con su skill. Después de cada uno, ciérralo contra los puntos de `## Cómo saber que funcionó` de esa skill y muestra la evidencia.
6. **Cierra el día** cuando el usuario lo diga: resume lo que cerró, lo que pasa a mañana y por qué, las decisiones nuevas y los riesgos o dependencias por registrar. Propón la entrada para `.pm/today.md`.

## Salida (formato fijo)

```
# Hoy · <producto> · <fecha>

Meta: <la respuesta del usuario, o "propuesta por el PM">

| # | Elemento | Skill | Resultado esperado | Bloque de tiempo | Por qué ahora (fuente) |

No hoy: <qué y por qué>
Aviso: <máximo 2 riesgos o fechas que se acercan, con fuente>
Cambios de archivos propuestos: <archivo → qué> (nada se aplica hasta que apruebes)
```

## La bitácora del día

`.pm/today.md` es de solo agregar: un bloque por día con la meta, lo que cerró (con evidencia), lo que pasó al día siguiente y la primera acción de mañana. Nunca se edita un día anterior. Si vive en otra ruta, defínela como `paths.today` en el perfil.

## Límites

- Máximo tres elementos, para proteger el foco; el resto queda en la cola.
- Ningún elemento sin un rol responsable, un resultado esperado y una fuente para el "por qué ahora".
- Lo que falta se escribe `[pending: confirm with <role>]`, nunca se adivina.
- Nada se envía, se publica ni se mueve por sí solo.

## Cómo saber que funcionó

- El usuario sale con máximo tres elementos concretos, cada uno con su skill y su resultado esperado.
- Cada "por qué ahora" cita una fila de un registro, una fecha, una nota de reunión o un elemento de la cola.
- Al final del día, cada elemento está cerrado con evidencia o pasó al siguiente día con un motivo, y la bitácora tiene un bloque nuevo.
