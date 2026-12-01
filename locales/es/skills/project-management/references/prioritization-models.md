# Modelos de priorización: WSJF, RICE, ICE, MoSCoW y cómo elegir

Propósito: los modelos de puntaje para ordenar proyectos, funciones o requisitos, con escalas, fórmulas, ejemplos resueltos y una regla para elegir uno.
Úsalo cuando: haya más candidatos que capacidad, deba defenderse un orden o haya que clasificar el alcance entre lo indispensable y lo opcional.

La priorización de funciones a nivel producto también se cubre en `/pm:definition`; Kano, calificación multicriterio, horizontes y frontera eficiente están en `references/prioritization-advanced.md`.

## Elegir un modelo

| Situación | Usa |
|---|---|
| Recursos limitados, el costo del retraso puede estimarse | Weighted shortest job first (WSJF) |
| De cara al cliente, el alcance es medible | RICE |
| Pasada rápida, ideación, pocos datos | ICE |
| Varios grupos de interesados en desacuerdo | MoSCoW |
| Muchos criterios incomparables | Calificación multicriterio (archivo avanzado) |
| La satisfacción del cliente es el motor | Kano (archivo avanzado) |
| Balance entre innovación y operaciones | Tres horizontes (archivo avanzado) |

Mucha presión de tiempo: ICE. Mucho tiempo: multicriterio. Problemas de alineación: MoSCoW antes de cualquier número. Empieza simple; agrega complejidad solo cuando lo simple falle.

## WSJF

Puntaje = (valor de negocio + criticidad en el tiempo + reducción de riesgo u oportunidad) / tamaño del trabajo.

| Escala 1 a 20 | 1 a 5 | 6 a 10 | 11 a 15 | 16 a 20 |
|---|---|---|---|---|
| Valor de negocio | Deseable | Moderado, para un subconjunto | Significativo | Crítico, transformacional |
| Criticidad en el tiempo | Puede esperar 12 meses o más | 6 a 12 meses | 3 a 6 meses | 1 a 3 meses |
| Reducción de riesgo o habilitación | Mínima | Alguna | Capacidades clave | Fundamental |
| Tamaño del trabajo (más alto significa más pequeño) | Más de 12 meses, muchas personas | 6 a 12 meses | 3 a 6 meses | Menos de 3 meses, pocas personas |

Ejemplo: A (valor 15, criticidad 12, riesgo 8, tamaño 14) obtiene 35/14 = 2.5. B (8, 18, 17, tamaño 10) obtiene 43/10 = 4.3, así que B va primero pese a su menor valor para el usuario, por su fecha límite y su reducción de riesgo.

## RICE

Puntaje = (alcance x impacto x confianza) / esfuerzo.

- Alcance: personas, procesos o sistemas afectados por periodo.
- Impacto: 3 masivo, 2 alto, 1 medio, 0.5 bajo, 0.25 mínimo.
- Confianza: 100 por ciento datos sólidos, 80 por ciento algunos datos, 50 por ciento datos débiles.
- Esfuerzo: persona-meses entre todos los equipos, incluidos planeación, pruebas, despliegue, capacitación.

Ejemplo: portal de autoservicio, alcance 50,000, impacto 1, confianza 0.8, esfuerzo 18, obtiene 2,222. Automatización de ventas, alcance 200, impacto 2, confianza 0.9, esfuerzo 12, obtiene 30. Compara solo dentro de una misma unidad de alcance; los puntajes de unidades distintas no son comparables.

## ICE

Puntaje = (impacto + confianza + facilidad) / 3, cada uno de 1 a 10 (10: revolucionario, seguro, trivial). Tabla de ejemplo: actualización de documentación (6, 9, 9) = 8.0 alto; rediseño móvil (8, 7, 5) = 6.7; plataforma de aprendizaje automático (9, 5, 3) = 5.7; migración de almacén de datos (7, 8, 2) = 5.7.

## MoSCoW

- Debe (Must): el proyecto fracasa sin ello (legal, proceso crítico, función central, seguridad).
- Debería (Should): importante, puede esperar de ser necesario (mucho valor, necesidad competitiva, demanda fuerte).
- Podría (Could): mejora la experiencia o la eficiencia si los recursos lo permiten.
- No (esta vez) (Won't): queda anotado para después; mantiene visible el crecimiento descontrolado.

Guía para la mezcla de esfuerzo: «debe» cerca de 60 por ciento, «debería» cerca de 20, «podría» cerca de 20. Más de 60 por ciento de «debe» significa que el alcance es demasiado grande; «debería» por encima de 30 por ciento invita al crecimiento descontrolado; «podría» por encima de 20 por ciento sugiere prioridades poco claras.

## Errores comunes

- Sobreingeniería: un modelo que toma más tiempo que la decisión. Simplifica.
- Inflación de puntajes: todo es alto. Fuerza un orden, califica de forma relativa, calibra con alguien ajeno al equipo.
- Manipulación: los patrocinadores inflan sus propios elementos. Califica de forma independiente, publica la justificación, compara las predicciones con los resultados.
- Parálisis por análisis: fija una fecha de decisión y un umbral de suficientemente bueno.

## Cómo saber que funcionó

- El modelo elegido encaja con la situación según la tabla de arriba y sus escalas están escritas junto a los puntajes.
- Los órdenes se calificaron de forma independiente y los sorprendentes se discutieron y explicaron.
- El orden predicho y el resultado observado se comparan al menos una vez por trimestre.
