# Puntaje RICE, equilibrio del portafolio y capacidad

Propósito: puntuar un backlog con RICE usando escalas fijas, equilibrar el portafolio, probar qué tan frágil es el orden y ajustarlo a la capacidad del equipo.
Úsalo cuando: debes ordenar muchas iniciativas de distinto alcance para un trimestre o una ronda de planeación y necesitas un cálculo repetible. El panorama de marcos y la guía de elección están en `references/prioritization-frameworks.md`; este archivo agrega las escalas, la interpretación y los pasos de capacidad.

## Fórmula y escalas

RICE = (alcance x impacto x confianza) / esfuerzo

| Componente | Significado | Escala que usa el ayudante |
|---|---|---|
| Alcance (reach) | Personas o cuentas afectadas por periodo | Un conteo (por ejemplo 5,000 por trimestre) |
| Impacto | Efecto en cada persona | masivo 3, alto 2, medio 1, bajo 0.5, mínimo 0.25 |
| Confianza | Qué tan seguras son las estimaciones | alta 100%, media 80%, baja 50% |
| Esfuerzo | Personas-mes de todas las funciones | xs 1, s 3, m 5, l 8, xl 13 |

Ejemplo resuelto: alcance 10,000, impacto masivo (3), confianza media (0.8), esfuerzo medio (5): 10,000 x 3 x 0.8 / 5 = 4,800.

**Lectura aproximada** (ajústala a tu propia escala de alcance): por encima de 1,000, candidato fuerte para el periodo; de 500 a 999, considerar; de 100 a 499, mantener en el backlog; por debajo de 100, necesita datos nuevos antes de reconsiderarse. Usa los rangos solo dentro de un mismo backlog, puntuado por las mismas personas.

**Advertencia sobre las escalas.** Cualesquiera que sean las escalas que elijas, escríbelas una sola vez para todo el equipo; mezclar escalas vuelve los números absurdos. Las estimaciones son manipulables (el alcance más que ninguna), RICE ignora las dependencias y subestima el trabajo de plataforma, así que combínalo con una revisión de dependencias (`/pm:dependencies`).

## Variantes

| Método | Fórmula | Uso |
|---|---|---|
| ICE (simple) | (impacto + confianza + facilidad) / 3, cada uno de 1 a 10 | Exploración temprana, estimaciones rápidas |
| ICE (forma de producto) | impacto x confianza x facilidad / 10 | Ordenar experimentos por aprendizaje por esfuerzo |
| RICE | como arriba | Planeación trimestral, comparación entre equipos |
| Costo de retraso | (valor + criticidad en el tiempo + reducción de riesgo) / tamaño | Elementos que pierden valor si llegan tarde (`/pm:discovery`, interrogatorio de un plan) |

## Clases de valor frente a esfuerzo

| Clase | Valor | Esfuerzo | Acción |
|---|---|---|---|
| Victoria rápida | Alto | Bajo | Hacer primero |
| Gran apuesta | Alto | Alto | Planear con cuidado, validar el caso |
| Relleno | Bajo | Bajo | Usar para llenar huecos de un periodo |
| Pérdida de tiempo | Bajo | Alto | Evitar salvo que se imponga |

Mezcla saludable de un periodo, como punto de partida: alrededor de 40% victorias rápidas, 30% grandes apuestas, 20% rellenos, 10% colchón. Evita un plan hecho solo de los elementos más grandes.

## Recorte del alcance con MoSCoW

Asigna alrededor del 60% de la capacidad a lo indispensable (must-have), 20% a lo recomendable (should-have), 10% a lo deseable (could-have), y escribe lo que no se hará (won't-have) como decisiones. Un elemento indispensable es una obligación legal, un trabajo central que no se puede hacer sin él, una promesa ya hecha o una necesidad de seguridad o de integridad de datos. Si todo es indispensable, la lista está mal; revisa los elementos que no se harán en cada versión.

## Procedimiento

1. **Reúne** las solicitudes de la retroalimentación, de los equipos comerciales, de la deuda técnica y de la estrategia; dale a cada una un planteamiento del problema de una línea.
2. **Puntúa** con las escalas de arriba, primero de forma individual y luego compara (regla de puntuación independiente en `references/prioritization-frameworks.md`).
3. **Analiza** el portafolio: conteo de victorias rápidas y grandes apuestas, concentración del esfuerzo, huecos estratégicos.
4. **Pon a prueba el orden.** Mueve cada estimación un paso (impacto, confianza, esfuerzo) y anota qué elementos cambian de lugar dos o más posiciones; confirma primero esas estimaciones. Pregunta qué pasa si el esfuerzo está equivocado por un factor de dos.
5. **Planea la capacidad.** Capacidad utilizable por periodo = personas x tiempo menos un colchón de alrededor del 20% para mantenimiento e imprevistos. Llena los periodos en orden de ranking hasta que el siguiente elemento ya no quepa; marca las dependencias y secuéncialas primero.
6. **Valida** contra las metas estratégicas y con las personas que lo construirán; revisa las dependencias que falten.
7. **Comparte** el orden con las escalas, los supuestos y lo que se dejó fuera; registra la decisión (`/pm:records`).
8. **Revisa de nuevo** cada periodo; compara el esfuerzo real con la estimación y corrige los insumos.

El ayudante `scripts/rice_scoring.py` (`references/scripts.md`) realiza los pasos 2 a 5 a partir de un CSV.

## Errores comunes

| Error | Prevención |
|---|---|
| Funcionalidades antes que problemas | Empieza cada elemento con su planteamiento del problema |
| Investigación sin fin | Acota en el tiempo las fases de investigación |
| Lanzar sin medir | Define la medida de éxito antes de construir |
| Ignorar la salud técnica | Mantén la parte de mantenimiento dentro del colchón |
| Sorprender a las partes interesadas | Comparte el orden pronto, con las razones |

## Cómo saber que funcionó

- Las escalas usadas están escritas junto al orden y se aplicaron a cada elemento.
- Los elementos frágiles se identificaron y sus estimaciones se confirmaron con quienes saben.
- El plan del periodo se mantiene dentro de la capacidad después del colchón, y los elementos fuera de alcance están listados.
