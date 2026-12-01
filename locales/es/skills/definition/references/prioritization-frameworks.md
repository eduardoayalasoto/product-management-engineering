# Marcos de priorización

Propósito: elegir y aplicar el método de puntaje adecuado para ordenar problemas de clientes, ideas e iniciativas, con la regla de votación independiente para la calificación en grupo.
Úsalo cuando: ordenes necesidades, funcionalidades o iniciativas; selecciones un marco; o resuelvas un desacuerdo con números.

## Principios

- Nunca dejes que los clientes diseñen soluciones. Prioriza problemas (oportunidades), no funcionalidades.
- Cuando un grupo califica, reúne los votos de forma independiente antes de cualquier discusión, para que la opinión más senior no sesgue a las demás. Revela todos juntos y luego discute las mayores diferencias.
- Los puntajes son insumos para una conversación; registra la decisión y la razón (`/pm:records`).

## Puntaje de oportunidad

Para cada necesidad del cliente, encuesta la importancia y la satisfacción y normaliza ambas a 0-1.

| Fórmula | Significado |
|---|---|
| Valor actual = importancia x satisfacción | Lo que se entrega hoy |
| **Puntaje de oportunidad = importancia x (1 - satisfacción)** | Tamaño de la brecha; más alto es mejor |
| Valor creado para el cliente = importancia x (S2 - S1) | S1 satisfacción antes, S2 después de una solución |

Grafica la importancia (vertical) contra la satisfacción (horizontal); importancia alta con satisfacción baja (arriba a la izquierda) es el punto ideal. Ordena problemas, no soluciones.

## ICE

Para ordenar rápido iniciativas con poca información. Considera valor, riesgo y economía.

- **I**mpacto = puntaje de oportunidad x número de clientes afectados
- **C**onfianza (1-10): toma en cuenta el riesgo
- **E**ase, facilidad (1-10): toma en cuenta la economía
- Puntaje = I x C x E. Primero los más altos.

## RICE

Desglosa el impacto para equipos más grandes que necesitan más granularidad.

- **R**each, alcance = número de clientes afectados
- **I**mpacto = puntaje de oportunidad (valor por cliente)
- **C**onfianza = 0-100%
- **E**sfuerzo = personas-mes
- Puntaje = (R x I x C) / E

## Panorama de nueve marcos

| Marco | Mejor para | Punto clave |
|---|---|---|
| Matriz de Eisenhower | Tareas personales | Urgente contra importante; para la gestión de las tareas propias de un individuo |
| Impacto contra esfuerzo | Tareas, iniciativas | 2x2 sencillo para un triage rápido; no es riguroso para decisiones estratégicas |
| Riesgo contra recompensa | Iniciativas | Como impacto contra esfuerzo pero toma en cuenta la incertidumbre |
| **Puntaje de oportunidad** | Problemas de clientes | Recomendado para problemas; importancia x (1 - satisfacción) |
| Modelo Kano | Entender expectativas | Imprescindibles, de desempeño, atractivas, indiferentes, inversas; sirve para entender, no para ordenar |
| Matriz de decisión ponderada | Decisiones de varios factores | Pondera los criterios, califica cada opción; ayuda a obtener el respaldo de los interesados |
| **ICE** | Ideas e iniciativas | Rápido; impacto x confianza x facilidad |
| **RICE** | Ideas a escala | (alcance x impacto x confianza) / esfuerzo |
| MoSCoW | Requisitos | Debe, debería, podría, no ahora (Must, Should, Could, Won't); solo para recortar un alcance cerrado, y viene de la gestión de proyectos, así que úsalo con cuidado |

## Cómo elegir

| Situación | Usa |
|---|---|
| Tienes datos de encuesta sobre necesidades | Puntaje de oportunidad |
| Muchas ideas, pocos datos, decisión rápida | ICE |
| Un equipo necesita comparar iniciativas de distinto alcance | RICE |
| Varios criterios y los interesados necesitan consenso | Matriz ponderada; acuerden primero los pesos |
| El alcance es fijo y debe reducirse | MoSCoW |
| Aprender qué deleita o qué se espera | Kano, y luego ordenar con otro método |

Para los supuestos, ordena por impacto x riesgo (`/pm:discovery`). Pasos de la matriz ponderada: enumera los criterios, asigna pesos que sumen 100%, califica cada opción de 1 a 5 por criterio, multiplica y suma, luego contrasta el resultado superior con la intuición e investiga cualquier diferencia.

## Cómo saber que funcionó

- El marco elegido corresponde con los datos disponibles y la fórmula del puntaje está escrita junto al orden.
- Los puntajes de grupo se reunieron de forma independiente antes de la discusión.
- El registro de decisiones deja constancia de qué se ordenó, los puntajes y lo que deliberadamente no se hizo.
