# Reporte ejecutivo de estatus

Propósito: un estatus de una página para patrocinadores y dirección que responde: dónde estamos, vamos conforme al plan, cuánto cuesta, qué podría salir mal, qué necesitan decidir.

Úsalo cuando: toque el reporte periódico (semanal, quincenal, a mitad del proyecto) o en una puerta de fase. Para la estructura y la voz del weekly consulta `/pm:stakeholders`; para la redacción de briefs y escalamientos consulta `references/executive-communication.md`.

## Secciones, en orden

| Sección | Contenido |
|---|---|
| Titular | Una oración: estatus y la razón principal |
| Estatus | Semáforo general más una línea por área (alcance, cronograma, presupuesto, calidad, equipo) |
| Cronograma vs plan | Hitos: fecha planeada, fecha pronosticada, estatus; tiempo transcurrido vs total |
| Presupuesto | Gastado, comprometido y pronosticado frente al total, con la fecha del registro, solo si la guía de voz permite cifras; si no, el estatus con palabras (en plan, en riesgo, excedido) y los números en un adjunto (reporte de presupuesto en `/pm:budget`) |
| Nivel de riesgo | Nivel general y los tres principales, la causa primero (`/pm:risks`) |
| Decisiones requeridas | Qué, de quién, para cuándo, con las opciones |
| Avance | Lo que se entregó desde el último reporte (demostrado, no iniciado) |
| Siguiente periodo | Foco y el hito o evento que importa |
| Fuentes | De dónde sale cada cifra, con fecha |

## Criterios del semáforo

| Luz | Cronograma | Presupuesto (pronóstico vs total) | Riesgo |
|---|---|---|---|
| Verde | Conforme al plan o con menos de 1 semana de retraso y una ruta de recuperación | Dentro del 3 % | Ningún elemento abierto amenaza un hito |
| Ámbar | 1-2 semanas de retraso, o un hito en riesgo | 3-10 % por encima | Un riesgo podría mover un hito; existe mitigación |
| Rojo | Más de 2 semanas de retraso, o se incumplirá una fecha comprometida | Más del 10 % por encima, o se usó la contingencia | Un riesgo se materializó o no existe mitigación |

Luz general = la peor de las áreas, salvo que el responsable explique por escrito por qué no. Adapta los umbrales al acta de constitución. Los índices de valor ganado (`/pm:budget`) pueden respaldar las luces de cronograma y costo.

## Reglas

1. Una página. Si necesita más, adjunta el detalle.
2. Causa antes que impacto. Primero los hechos, luego el juicio.
3. Cada cifra tiene fuente y fecha.
4. Las decisiones solicitadas llevan fecha límite y responsable.
5. Sin sorpresas: un Rojo aparece primero en una conversación en Ámbar, no solo en el reporte.
6. Sigue las reglas del perfil sobre nombres y cifras; por defecto, roles en lugar de nombres.
7. El reporte es un borrador hasta que el usuario lo apruebe; entonces se guarda con la fecha.

## Proceso

1. Toma lo más reciente del sprint review, del registro y de los tableros de tu herramienta de seguimiento.
2. Llena las secciones; fija las luces según los criterios, no según el ánimo.
3. Pide a los responsables de las líneas en Ámbar y Rojo la causa y las opciones.
4. Envía y luego registra las decisiones tomadas (`/pm:records`).

## Cómo saber que funcionó

- El reporte cabe en una página y tiene todas las secciones en el orden fijo.
- Cada luz se puede rastrear hasta un criterio y una fuente.
- Cada decisión solicitada tiene un responsable y una fecha.
- La respuesta de la dirección fue una decisión, no una solicitud de datos faltantes.
