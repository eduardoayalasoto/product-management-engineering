# Triage de solicitudes entrantes

Propósito: un procedimiento repetible de recepción y decisión para una sola solicitud que llega de un cliente, un interesado o un compañero, de modo que toda solicitud tenga una respuesta, un responsable y una razón registrada.
Úsalo cuando: llega una solicitud y alguien debe decidir rápido. Para muchas solicitudes a la vez usa `references/feature-requests.md`.

## 1. Recepción (captura, no decidas)

Registra: quién solicita y su rol; fecha; la solicitud en sus palabras; la situación que hay detrás; la fecha límite que reclama y por qué; con qué frecuencia ocurre la necesidad; qué hace hoy. Pregunta una vez: "¿Qué intentas lograr y qué pasa si no se logra?" Acusa recibo dentro del tiempo de respuesta acordado en el perfil.

## 2. Clasificar

| Tipo | Señal | Ruta |
|---|---|---|
| Defecto | Algo que funcionaba o estaba especificado está mal | Cola de correcciones; prioriza por severidad y usuarios afectados |
| Pregunta o mal uso | La capacidad existe | Responde; considera si el producto debería ser más claro |
| Cambio pequeño | Cabe en el alcance actual, poco esfuerzo, poco riesgo | Decide ahora frente a la definición de listo |
| Necesidad nueva | No está cubierta por el alcance | Ejecuta el paso 3 |
| Cambio de alcance | Altera el alcance, la fecha o el costo comprometidos | Control de cambios (`/pm:capacity-changes`) |
| Duplicado | La misma necesidad ya está registrada | Enlaza al elemento existente y agrega la evidencia |

## 3. Decidir (necesidades nuevas)

Responde en orden y detente en la primera respuesta decisiva:

1. **¿El problema es real?** ¿Hay evidencia de primera mano de la situación o solo la afirmación de quien solicita? Si es solo una afirmación, márcalo como hipótesis y planea una verificación barata (`references/interviews.md`).
2. **¿Sirve a la meta o a la estrategia actual?** Si no, rechaza o deja en espera con la razón.
3. **¿Qué tan grande es la necesidad?** Personas afectadas x frecuencia x severidad. Usa el puntaje de oportunidad si hay datos.
4. **¿Cuál es la respuesta más pequeña?** Una solución alterna, una configuración, un servicio manual o una corrección de datos antes que una funcionalidad.
5. **Costo y riesgo:** esfuerzo (S, M, L, XL), dependencias, supuestos por probar (`references/assumptions.md`).
6. **Compara** con los compromisos actuales: ¿qué se mueve si esto entra? Decide con quien es dueño de la capacidad.

## 4. Resultado y respuesta

| Decisión | Qué pasa |
|---|---|
| Hacer ya | Crea el elemento con criterios de aceptación y responsable; indica qué desplaza |
| Planear a continuación | Agrégalo al backlog con el problem statement, no con la solución propuesta |
| Probar primero | Nombra el experimento, el responsable y la fecha |
| En espera | Deja escrito el disparador para retomarlo (un número, una fecha o un evento) |
| Rechazar | Di que no con la razón y, cuando se pueda, una alternativa |

Responde a quien solicita con la decisión, la razón, qué sigue y cuándo volverá a saber de ti. Nunca respondas con una entrada silenciosa en el backlog.

## 5. Registro

Una línea de registro por solicitud: id, fecha, solicitante, problem statement, tipo, decisión, razón, responsable, disparador de revisión. Las decisiones con efectos en el alcance o el costo van al registro de decisiones (`/pm:records`). Revisa los elementos en espera el día de planeación de la cadencia (`/pm:cadence`) y busca patrones que apunten a un tema.

## Cómo saber que funcionó

- Toda solicitud tiene tipo, decisión y razón registrados dentro del tiempo de respuesta acordado.
- Quien solicitó recibió una respuesta que indica qué sigue.
- Los elementos en espera y rechazados llevan un disparador de revisión o una alternativa.
