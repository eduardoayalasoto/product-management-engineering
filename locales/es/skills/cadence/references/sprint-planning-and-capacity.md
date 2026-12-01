# Planeación del sprint y capacidad

Planea un sprint en torno a una meta y una capacidad realista, y recorta pronto cuando el compromiso no quepa.
Úsalo cuando: un sprint esté por comenzar, o el compromiso siga excediendo lo que el equipo termina. Plantilla: `/pm:work-system-setup` (plantilla de planeación de sprint).

## Antes de la reunión

1. Sprint anterior cerrado: completado, arrastrado y por qué (`references/sprint-review.md`).
2. Los primeros elementos del backlog cumplen la definición de listo (`/pm:definition`): criterios comprobables, estimados, dependencias nombradas, caben en un sprint.
3. Disponibilidad reunida por persona.
4. Dependencias y riesgos que vencen en este sprint listados (`/pm:dependencies`, `/pm:risks`).

## Meta del sprint

Una oración que describa un resultado que pueda demostrarse en el review ("El inicio de sesión con Google funciona de punta a punta en todas las plataformas"), no una lista de elementos. Cada elemento comprometido debería servir a la meta; los que no, son extra o se aplazan.

## Capacidad a partir de la disponibilidad

Para cada persona: días laborales del sprint, menos feriados y descansos (`calendar.holidays`, `calendar.breaks` en el perfil), menos permisos planeados y reuniones fijas, por un factor de enfoque (típicamente de 0.6 a 0.8, para cubrir reviews, soporte e interrupciones).

| Paso | Fórmula |
|---|---|
| Días disponibles | Días laborales menos días libres |
| Días de enfoque | Días disponibles por el factor de enfoque |
| Capacidad en puntos | Días de enfoque por los puntos recientes del equipo por día de enfoque |

Sin historial, usa el primer sprint para aprender: planea con holgura, mide, ajusta. Usa el promedio de los últimos tres sprints, no el mejor. Consulta `/pm:capacity-changes` para cambios en el tamaño del equipo.

## Escalas de estimación

Elige una y mantenla: puntos de Fibonacci (1, 2, 3, 5, 8, 13), tallas de camiseta mapeadas a puntos, o días ideales. Los puntos miden esfuerzo relativo e incertidumbre, no horas. Todo lo que pase de 8 se divide antes del compromiso. Estima como equipo; las personas que hacen el trabajo dan el número, y un desacuerdo amplio significa un elemento poco claro, así que aclara antes de promediar.

## Revisión del compromiso

| Comprometido vs capacidad | Lectura | Acción |
|---|---|---|
| Hasta 100 por ciento | Cabe | Comprometer |
| De 100 a 110 por ciento | Justo | Comprometer solo si lo extra es un elemento adicional sin dependencias |
| Más de 110 por ciento | Excedido | Recortar antes de que termine la reunión |

Ejemplo: 21 comprometidos contra una capacidad de 20 está dentro de la tolerancia si el elemento más pequeño se marca como extra; 28 contra 20 no.

## Qué recortar cuando se excede la capacidad

1. Elementos que no sirven a la meta del sprint.
2. Elementos con una dependencia sin resolver o un insumo faltante.
3. Los elementos más grandes y con más incertidumbre (mejor divídelos y conserva la parte que sirve a la meta).
4. Último recurso: reducir el alcance de un elemento y reescribir su "Terminado cuando".
Nunca recortes pruebas ni revisión para que quepa; nunca agregues trabajo oculto para "hacerlo caber".

## Cierre

Cada persona confirma su parte; el plan se registra en el registro de sprints (plantilla en `/pm:work-system-setup`): capacidad, comprometido y una estimación de salud. Las tareas pasan al gestor con responsable y sprint.

## Cómo saber que funcionó

- El sprint tiene una oración de meta y cada elemento comprometido se rastrea hasta ella.
- Los puntos comprometidos no exceden la capacidad en más de 10 por ciento, y el cálculo de capacidad está escrito.
- Cada elemento comprometido cumple la definición de listo.
- Todo lo recortado se nombra con su razón y queda en el backlog.
