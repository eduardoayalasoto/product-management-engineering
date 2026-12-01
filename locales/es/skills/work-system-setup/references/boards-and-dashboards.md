# Tableros y dashboards

Cómo configurar las vistas que el equipo lee todos los días (tableros) y las vistas de resumen que leen los líderes (dashboards), y qué filtros las alimentan.

Úsalo cuando: el tablero no coincide con el flujo de trabajo, los standups se dispersan, o un líder pide una cifra que ninguna vista muestra.

## Tableros

| Elección | Regla |
|---|---|
| Columnas | Una por estado del flujo, en orden; asigna cada una a una categoría de estado |
| Límites | Un límite de trabajo en curso por columna de en curso; marca los excesos de forma visible |
| Filas | Carriles por área o por objetivo; un carril extra para elementos marcados |
| Tarjeta | Id, título, responsable, estimación, marca; nada más |
| Fuente | Un filtro guardado (`references/filter-examples.md`), cuyo dueño es el facilitador |
| Filtros rápidos | Míos, bloqueados, errores, sin responsable |
| Vista de backlog | Ordenada por prioridad; solo elementos no programados; estimación visible |

El tablero del sprint y la vista de backlog son vistas distintas de la misma familia de filtros; nunca mantengas una copia editada a mano.

## Secuencia para construir un dashboard

1. Nombra al lector y la pregunta.
2. Elige el filtro que la responde.
3. Agrega el widget: resultados del filtro, burndown, velocidad, creados frente a resueltos, gráfica circular de estados, elementos con antigüedad.
4. Coloca el widget más importante arriba a la izquierda; limítate a seis widgets.
5. Define la actualización y el uso compartido.
6. Entrégalo al lector y anota quién es su responsable.

## Catálogo de dashboards

| Dashboard | Widgets | Lector |
|---|---|---|
| Sprint | Burndown, elementos por estado, lista de marcados | Equipo, a diario |
| Flujo | Tiempo de ciclo, rendimiento (throughput), elementos con antigüedad, creados frente a resueltos | Equipo, retrospectiva |
| Entrega | Tendencia de velocidad, precisión del compromiso, arrastre | Líder del proyecto |
| Calidad | Defectos abiertos por severidad, defectos escapados, tendencia de errores | Equipo, patrocinador |
| Ejecutivo | Hitos, riesgos, preparación del lanzamiento | Patrocinador |

Las definiciones de métricas viven en `/pm:analytics`; no le des a una métrica un segundo significado aquí.

## Reportes iniciales

| Reporte | Filtro de origen |
|---|---|
| Reporte de sprint | `sprint = <sprint>` |
| Velocidad | Elementos terminados en sprints cerrados, estimaciones sumadas |
| Tendencia de errores | `type = bug AND created >= -30d` |
| Análisis de bloqueos | `priority = highest AND state != done` |
| Capacidad | Estimaciones por persona en sprints abiertos |

## Rendimiento y mantenimiento

- Menos widgets cargan más rápido y se leen.
- Usa filtros guardados; evita consultas de texto pesadas improvisadas.
- Revisa los dashboards en cada hito; elimina los que nadie abrió en el último trimestre.
- Archiva los tableros de proyectos terminados en lugar de eliminarlos.

## Versión con archivos simples

Un `dashboard.md` generado a partir de los archivos de elementos (conteos por estado, lista de antigüedad, lista de marcados, tabla de velocidad a partir del registro de sprints) y una sección de tablero en `tracker/README.md`. Regenéralo en el daily.

## Cómo saber que funcionó

- Cada columna del tablero corresponde a un estado y cada widget del dashboard a un filtro con nombre.
- El facilitador conduce el daily desde el tablero sin abrir ninguna otra vista.
- Cada dashboard nombra a un lector y ese lector lo abrió en el último mes.
