# Estimación y métricas de flujo

Propósito: dimensionar el trabajo con story points o sin ellos, y medir el flujo (tiempo de ciclo, rendimiento, trabajo en curso, antigüedad) cuando los puntos son la herramienta equivocada.
Úsalo cuando: el refinamiento necesita un método de dimensionamiento, un equipo pregunta «¿por qué los puntos nos confunden?» o quieres pronósticos que no dependan de estimaciones. Matemática del pronóstico: `references/velocity-forecasting.md`.

## Story points

Los puntos expresan tamaño relativo: esfuerzo, complejidad e incertidumbre juntos, no horas. Elige una escala y mantenla: la secuencia 1, 2, 3, 5, 8, 13 (los saltos crecen porque la incertidumbre crece), tallas de camiseta equivalentes a puntos, o días ideales.

| Puntos | Complejidad | Ejemplo típico |
|---|---|---|
| 1 | Trivial | Corregir una etiqueta o una errata |
| 2 | Simple | Agregar un campo con una regla simple |
| 3 | Pequeña | Un formulario nuevo o crear y leer básicos |
| 5 | Media | Una funcionalidad con varios componentes |
| 8 | Grande | Varias integraciones o un conjunto complejo de reglas |
| 13 | Muy grande | Divídela |
| 21 o más | Épica | Hay que dividirla |

Factores que mueven una estimación: incógnitas, dependencias de otros sistemas o equipos, complejidad de las pruebas, complejidad de los datos y de las transformaciones, cantidad de cambios en la interfaz.

Cómo estimar en equipo:
1. Elige un elemento de referencia que todos conozcan y llámalo 3 (o lo que convenga).
2. Cada persona elige en privado y todos revelan a la vez (planning poker), para que el primer número no ancle.
3. Los valores extremos explican primero su razonamiento; se discuten las incógnitas y se vota de nuevo, máximo dos veces.
4. Si el desacuerdo sigue siendo amplio, el elemento no está claro: refínalo o haz un spike, y luego estima.
5. Todo lo que pase de 8 se divide antes del compromiso.

Reglas: quienes hacen el trabajo dan el número; nunca conviertas puntos a horas para una persona; nunca compares la velocidad entre equipos; no se permite reestimar después del hecho para mejorar las cifras.

## Cuando los puntos confunden

Señales: los puntos se negocian para ajustarse a una fecha límite; el mismo elemento es «5» para una persona y «13» para otra; la velocidad es una meta de desempeño; la mayoría de los elementos se agrupa en un solo tamaño. Alternativas:

- **Contar elementos.** Si los elementos son más o menos parecidos tras dividirlos, el rendimiento (elementos terminados por periodo) pronostica igual de bien que los puntos y no cuesta reunión de estimación.
- **Dimensionar por regla.** Divide hasta que cada elemento quepa en un sprint, idealmente en pocos días; luego pronostica por conteo y tiempo de ciclo.
- **Clase de servicio.** Agrupa los elementos (estándar, urgente, fecha fija) y observa el tiempo de ciclo de cada grupo.

## Métricas de flujo

| Métrica | Definición | Lectura |
|---|---|---|
| Tiempo de ciclo | Desde que se empieza el trabajo hasta que está terminado, por elemento | Mediana y percentil 85; la cola larga muestra trabajo atorado |
| Tiempo de entrega (lead time) | Desde la solicitud o idea hasta la entrega | Lo que siente el cliente; incluye la espera en el backlog |
| Rendimiento | Elementos terminados por semana o sprint | Base de los pronósticos por conteo |
| Trabajo en curso | Elementos iniciados y no terminados | Mantenlo bajo; más elementos abiertos significan tiempos de ciclo más largos |
| Antigüedad del elemento | Tiempo que un elemento abierto lleva en curso | Revisa primero los más viejos; si superan el tiempo de ciclo del percentil 85, están en riesgo |
| Tiempo bloqueado | Proporción del tiempo que los elementos pasan bloqueados | Una meta para el proceso de impedimentos |

Relación de Little: el tiempo de ciclo promedio es aproximadamente el trabajo en curso dividido entre el rendimiento. Menos trabajo en curso, tiempo de ciclo más corto, sin esfuerzo adicional.

Un pronóstico simple por conteo: toma el rendimiento de los últimos ocho a doce periodos, muéstrealo al azar para la cantidad de periodos por delante, repite miles de veces y lee las bandas de confianza (mismo método que `references/velocity-forecasting.md`). El script de `references/scripts.md` puede hacerlo tratando los «puntos» como «elementos».

Metas como punto de partida (adáptalas al contexto): tiempo de ciclo menor a un sprint, trabajo en curso como máximo igual al número de desarrolladores, rendimiento estable o creciente, escape de defectos a la baja, tiempo de entrega menor a dos sprints.

## Capacidad y colchones

La capacidad del sprint en puntos es la velocidad promedio por la disponibilidad, ajustada por ausencias y feriados conocidos:

| Escenario | Factor de disponibilidad |
|---|---|
| Sprint completo, nadie ausente | 1.0 |
| Un integrante ausente la mitad del sprint | 0.9 |
| Un feriado dentro del sprint | 0.8 |
| Varios integrantes ausentes | 0.7 |
| Mucho trabajo de lanzamiento o guardia | 0.75 |

Capas del compromiso: comprometido del 80 al 85 por ciento de la capacidad ajustada, extra opcional (stretch) del 10 al 15 por ciento (opcional, solo si todo sale bien), colchón del 5 al 10 por ciento para trabajo no planeado y errores. Una variante por horas: integrantes por días por horas por día por un factor de enfoque de 0.6 a 0.8, y luego dividido entre las horas por punto aprendidas del historial.

Ejemplo: velocidad promedio 30, disponibilidad 0.9, ajustada 27; compromete 23, stretch 4.

## Errores comunes

| Error | Solución |
|---|---|
| Planificar al 100 por ciento de la capacidad | Planifica del 80 al 85 por ciento; deja un colchón |
| Todos los elementos son grandes | Mezcla tamaños; divide el más grande |
| El stretch se usa para ocultar un sobrecompromiso | El stretch es trabajo opcional que a nadie se le reprocha no alcanzar |
| Estimar los errores como si fueran gratis | Reserva capacidad para ellos o dimensiónalos |
| Usar un sprint atípico como línea base | Usa el promedio de los últimos tres |

## Cómo saber que funcionó

- Cada elemento comprometido tiene como máximo 8 puntos (o cabe en un sprint según la regla del propio equipo).
- Las estimaciones vinieron de quienes hacen el trabajo y se revelaron a la vez, no se anunciaron.
- El tiempo de ciclo, el rendimiento y el trabajo en curso se registran por sprint y se leen como tendencias.
- El cálculo de capacidad está por escrito y el compromiso queda en el 85 por ciento de ella o por debajo.
