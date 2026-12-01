# Métricas del sprint

Mide la entrega del sprint con unos pocos números honestos y léelos como tendencias, no como calificaciones.
Úsalo cuando: cierres un sprint, prepares un reporte o el equipo pregunte si está mejorando. Métricas de entrega y de flujo más amplias: `/pm:analytics`.

## Métricas centrales

| Métrica | Definición | Lectura |
|---|---|---|
| Velocidad | Puntos de los elementos que cumplieron la definición de terminado en el sprint | Ayuda de planeación; compárala solo con el historial del propio equipo |
| Precisión del compromiso | Completado dividido entre comprometido, en porcentaje | De 85 a 100 por ciento es saludable; siempre 100 o siempre 60 es una señal |
| Arrastre | Puntos comprometidos pero no completados | Un arrastre creciente significa sobrecompromiso o elementos demasiado grandes |
| Burndown | Puntos restantes por día frente a la línea ideal | Plano y luego un precipicio significa que el trabajo termina tarde, en un solo lote |
| Cambio de alcance | Puntos agregados o quitados tras el inicio | Un cambio grande significa que la meta era inestable |
| Salud del sprint | Verde, Amarillo o Rojo, ver abajo | Un juicio con una razón escrita |

Ejemplo: comprometidos 21, completados 20, arrastrado 1: precisión 95 por ciento, velocidad 20.

Solo cuentan los elementos que cumplieron la definición de terminado. No se permite crédito parcial; un elemento a medias se arrastra completo (o se divide antes de que termine el sprint, contando la parte terminada).

## Semáforo de salud

| Color | Criterio |
|---|---|
| Verde | En camino de cumplir la meta del sprint; bloqueos resueltos dentro de sus temporizadores; sin alcance no planeado por encima del 10 por ciento |
| Amarillo | Meta en riesgo o un bloqueo fuera de su temporizador con un plan para recuperarse |
| Rojo | La meta no se cumplirá, o un bloqueo amenaza un hito comprometido sin ninguna acción posible dentro de lo acordado |

El facilitador propone el color con la fila del criterio que lo justifica; el líder de proyecto decide. Alimenta el semáforo del reporte weekly (`/pm:cadence`).

## Lectura de tendencias

- Usa el promedio de los últimos tres sprints; un solo sprint es ruido.
- Velocidad al alza con calidad estable es mejora; velocidad al alza con defectos escapados al alza es un intercambio.
- Un cambio en el tamaño del equipo, la escala de estimación o los feriados reinicia la línea base; anótalo en el registro.
- Registra cada sprint en el registro de sprints (plantilla en `/pm:work-system-setup`) para poder calcular tendencias a partir de archivos.
- Mientras un sprint está en curso, deja Completado y Salud como `—`. La velocidad y la precisión del compromiso se calculan solo para los sprints con un valor de Completado registrado; un sprint sin él se muestra como «en curso», nunca como cero.

## Precauciones contra la manipulación

- Nunca compares velocidad entre equipos y nunca la fijes como meta; los puntos se inflan cuando se premian.
- No premies la precisión del 100 por ciento; oculta el sandbagging (subestimar a propósito).
- No cuentes elementos que se saltaron la revisión o las pruebas.
- No se permite reestimar después del hecho para mejorar los números.
- Acompaña cada número de eficiencia con un número de calidad (defectos, retrabajo).
- Discute los números en la retro como preguntas ("¿qué nos frenó?"), no como calificaciones.

## Uso de los números

En el review: muestra lo completado frente a lo comprometido con los elementos demostrados (`references/sprint-review.md`). En el planning: usa la velocidad promedio para fijar la capacidad (`references/sprint-planning-and-capacity.md`). En el reporte: da la tendencia y la salud con la causa primero.

## Cómo saber que funcionó

- Cada sprint cerrado tiene comprometido, completado, arrastrado y salud registrados el mismo día.
- La velocidad se cita como promedio de tres sprints y solo cuenta elementos que cumplieron la definición de terminado.
- Cada Amarillo o Rojo cita la fila del criterio y nombra la causa.
