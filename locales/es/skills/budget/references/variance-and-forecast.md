# Variación y pronóstico

Propósito: convertir el registro en unos pocos números y una reacción clara. Aritmética simple, sin necesidad de herramientas.

Úsalo cuando: en cada revisión (semanal o por sprint), antes de una actualización ejecutiva o cuando alguien pregunte «¿todavía podemos costear esto?».

## Fórmulas

| Medida | Fórmula |
|---|---|
| Variación | Planeado - Pronóstico |
| Variación % | Variación / Planeado x 100 |
| Gastado % | Gastado / Presupuesto total aprobado x 100 |
| Tasa de consumo | Gastado en el periodo / duración del periodo (por ejemplo por semana) |
| Presupuesto restante | Total aprobado - Gastado - Comprometido (aún no gastado) |
| Autonomía | Presupuesto restante / tasa de consumo, en periodos |
| Pronóstico al término | Gastado + estimado para terminar (de abajo hacia arriba por partida) |

Verificación: el pronóstico al término debería estar cerca de Gastado + tasa de consumo x periodos restantes. Una brecha grande significa que uno de los dos está mal.

## Pronóstico

Actualiza partida por partida, no escalando el total. Para cada partida con trabajo pendiente, pregunta al dueño: qué ya se gastó, qué está comprometido, qué más se espera. Escribe la razón cada vez que se mueva un pronóstico.

## Umbrales y reacciones

Fija los umbrales en el acta de constitución; estos son los valores por defecto.

| Variación % (total del proyecto) | Nivel | Reacción |
|---|---|---|
| Por encima de -3% (incluido cualquier subejercicio) | Verde | Anotar; continuar |
| -3% a -10% | Ámbar | El dueño explica la causa; se listan opciones; revisión el siguiente periodo |
| Más allá de -10%, o cualquier uso de la contingencia | Rojo | Escalar con una solicitud de decisión: recortar alcance, agregar fondos o mover la fecha |
| Tasa de consumo por encima del plan durante 2 periodos seguidos | Ámbar | Revisa si es un gasto adelantado o un sobrecosto real |

Aplica los mismos niveles a cada fase y a las partidas por encima de un tamaño declarado.

## Opciones cuando se excede

1. Reducir el alcance (`/pm:definition`, lista de «fuera del alcance»).
2. Mover trabajo a una fase posterior.
3. Usar la contingencia, con aprobación.
4. Pedir más fondos, con la causa y el nuevo pronóstico.
5. Aceptar y registrar el riesgo (`/pm:risks`).

Cada decisión se registra (`/pm:records`) con fecha y aprobador.

## Cómo saber que funcionó

- La variación, la tasa de consumo y la autonomía se escriben en cada revisión con la fecha del registro.
- Todo nivel Ámbar o Rojo tiene una causa, opciones y un dueño.
- Un pronóstico que se movió siempre tiene una razón declarada.
- El pronóstico al término y la proyección de la tasa de consumo coinciden, o la brecha está explicada.
