---
name: budget
description: "Úsala cuando un producto o proyecto necesite un presupuesto o control de costos: armar el presupuesto por categoría y fase, dar seguimiento a lo planeado frente a lo comprometido, lo gastado y el pronóstico, calcular la tasa de consumo y la variación, decidir la reacción cuando el gasto se desvía, manejar la contingencia y la aprobación de cambios, una vista simple de valor ganado (valor planeado, valor ganado, costo real, SPI, CPI) que compara el gasto con el cronograma y el alcance entregados, reportar el presupuesto en una actualización ejecutiva y cerrar el presupuesto al terminar el proyecto. Funciona sobre un registro en Markdown; cualquier herramienta de finanzas o de seguimiento es un adaptador opcional."
---

# Presupuesto y control de costos

El dinero es una restricción igual que el tiempo y el alcance. Esta skill mantiene un solo registro, revisado con un ritmo fijo, para que la pregunta «¿estamos dentro del presupuesto?» tenga una respuesta verificable.

## Los cuatro números

| Número | Significado |
|---|---|
| Planeado | Presupuesto aprobado para la partida |
| Comprometido | Prometido pero aún no pagado (pedidos, contratos, esfuerzo reservado) |
| Gastado | Ya incurrido |
| Pronóstico | Costo final esperado de la partida (lo gastado más lo que todavía se espera) |

Variación = Planeado - Pronóstico. Negativa significa que se excede el presupuesto.

## Rutina

1. Arma el presupuesto al redactar el acta de constitución, por categoría y fase (`/pm:definition`, `references/budget-model.md`). Reserva la contingencia por separado.
2. Registra cada compromiso y cada costo en `assets/budget-register.md`; una fila por partida.
3. En cada revisión (semanal o por sprint, `/pm:cadence`), actualiza Comprometido, Gastado y Pronóstico, y luego calcula la variación y la tasa de consumo (`references/variance-and-forecast.md`).
4. Compara el gasto con el cronograma y el alcance entregados mediante la vista de valor ganado (`references/earned-value-lite.md`).
5. Reacciona según el umbral: dentro de la tolerancia, anótalo; por encima, escala con una solicitud de decisión (`/pm:stakeholders`).
6. Reporta en la actualización ejecutiva (`references/budget-reporting.md`).
7. Todo cambio al presupuesto aprobado pasa por control de cambios (`/pm:capacity-changes`) y se registra como una decisión (`/pm:records`).

## Reglas

- La moneda y el periodo se declaran una sola vez al inicio del registro.
- El pronóstico es un juicio, no aritmética: cámbialo cuando aprendas algo y escribe por qué.
- La contingencia se libera solo con una aprobación registrada.
- Una cifra en un reporte cita la fecha del registro.
- Los riesgos de costo se siguen en `/pm:risks`; los compromisos con proveedores, en `/pm:dependencies`.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/budget-model.md` | Armes el presupuesto: categorías, fases, contingencia, aprobación |
| `references/variance-and-forecast.md` | Calcules la variación, la tasa de consumo y el pronóstico; elijas la reacción |
| `references/earned-value-lite.md` | Verifiques si el gasto coincide con el avance, con fórmulas sencillas |
| `references/budget-reporting.md` | Muestres el presupuesto en una actualización ejecutiva o en una puerta de fase |

Plantilla: `assets/budget-register.md`.

## Cómo saber que funcionó

- Cada fila tiene un dueño y un estado, y la fecha del registro está dentro del último periodo de revisión.
- La variación y la tasa de consumo se calculan en cada revisión y la reacción está escrita junto a ellas.
- Todo cambio al presupuesto aprobado tiene una aprobación registrada.
- La actualización ejecutiva muestra lo gastado, lo comprometido y el pronóstico frente al total, con la fecha del registro, salvo que la voz declarada para los interesados (`.pm/voice.md`) diga que no hay cifras: entonces expresa el estado del presupuesto con palabras y los números van en un adjunto (`references/budget-reporting.md`).
