# Métricas de entrega

Mide qué tan confiable y qué tan rápido entrega un equipo, con métricas de flujo que funcionan con cualquier gestor de tareas o con archivos simples.
Úsalo cuando: reportes la entrega a un patrocinador, preguntes si el equipo está mejorando o diagnostiques una entrega lenta. Los números por sprint están en `/pm:cadence` (métricas de sprint).

## Métricas

| Métrica | Definición | Unidad |
|---|---|---|
| Tendencia de velocidad | Puntos terminados por sprint, promedio de tres sprints | Puntos |
| Rendimiento (throughput) | Elementos terminados por periodo | Elementos por semana |
| Tiempo de ciclo | Desde que el trabajo empieza hasta que termina | Días |
| Tiempo de entrega (lead time) | Desde que el elemento se crea (o se solicita) hasta que termina | Días |
| Antigüedad del trabajo en curso | Días que cada elemento abierto lleva en curso | Días |
| Tasa de escape de defectos | Defectos encontrados después del lanzamiento entre todos los defectos encontrados | Porcentaje |
| Planeado vs terminado | Elementos o puntos terminados que estaban planeados al inicio del sprint, entre lo planeado | Porcentaje |

Escribe cada definición con su evento de inicio y de fin, los estados que cuentan y el denominador (`references/metric-definitions.md`). Ejemplo: el tiempo de ciclo empieza cuando un elemento entra a En curso y termina cuando entra a Terminado.

## Cómo leerlas

- Usa la mediana y el percentil 85 del tiempo de ciclo, no el promedio; unos pocos elementos largos distorsionan la media. «El 85 por ciento de los elementos termina en N días» es un pronóstico utilizable.
- Tiempo de entrega menos tiempo de ciclo es tiempo de espera en el backlog; si es grande, el cuello de botella es la priorización, no la entrega.
- Rendimiento estable con trabajo antiguo al alza significa que los elementos se empiezan pero no se terminan; baja el límite de trabajo en curso.
- Velocidad al alza pero rendimiento plano significa estimaciones infladas.
- El escape de defectos sube mientras sube la velocidad: la rapidez se está pagando con calidad.
- Planeado vs terminado de forma constante por debajo del 80 por ciento: sobrecompromiso o alcance inestable (planeación en `/pm:cadence`).

## Higiene de datos

- Los elementos deben cambiar de estado el día en que el trabajo cambia de estado, o los tiempos serán incorrectos.
- Excluye los elementos cancelados; repórtalos por separado.
- Compara lo comparable: los errores, las historias y los spikes tienen tiempos de ciclo distintos, así que segmenta.
- Las muestras pequeñas (menos de 10 elementos) son solo indicativas; dilo.
- Usa agregados y roles, no nombres, al reportar.

## Reporte

| Audiencia | Muestra | Ritmo |
|---|---|---|
| Equipo | Distribución del tiempo de ciclo, elementos antiguos, bloqueos | Cada sprint, en la retro |
| Líder del proyecto | Tendencia de velocidad, planeado vs terminado, rendimiento, escape de defectos | Semanal |
| Patrocinador | Avance contra hitos, rango del pronóstico, riesgos, primero la causa | Según el ritmo de gobierno (`/pm:stakeholders`) |

Da una tendencia de al menos tres periodos, un rango para cualquier pronóstico, salvedades y la siguiente pregunta. La disposición de un dashboard se cubre en `references/metrics-dashboard.md`. Nunca uses estos números para clasificar personas.

## Cómo saber que funcionó

- Cada métrica tiene una definición escrita con evento de inicio, evento de fin y denominador.
- El tiempo de ciclo se reporta como mediana y percentil 85 con el tamaño de la muestra.
- Cada reporte indica la tendencia, una salvedad y una decisión que los números respaldan.
