# Diseño del tracker

Diseña el tracker de trabajo (cualquier herramienta, o una carpeta de archivos Markdown) para que el equipo vea el estado, la carga y el flujo sin tener que preguntar.
Úsalo cuando: arranca un proyecto, el flujo de trabajo sigue generando discusiones, o no se pueden obtener métricas.

## Estados del flujo de trabajo

Mantén de cinco a siete estados. Cada uno tiene una regla de entrada y una regla de salida.

| Estado | Regla de entrada | Regla de salida |
|---|---|---|
| Backlog | El elemento existe con un título y un motivo | Cumple la definición de listo |
| Ready | Criterios verificables, estimado, dependencias nombradas | Se incorpora a un sprint |
| In progress | Responsable asignado, sprint definido | Trabajo completo, cambio enviado |
| In review | Revisor asignado automáticamente | Revisión aprobada o cambios solicitados |
| In test | Revisión aprobada, compilación disponible | Criterios demostrados, sin defectos abiertos |
| Done | Cumple la definición de terminado (`/pm:definition`) | Terminal |

Bloqueado es una marca sobre un elemento, no un estado: el elemento conserva su estado y el tablero muestra ambos. Activa la marca nombrando el insumo que falta, quítala cuando llegue el insumo y regístralo en el registro de impedimentos.

## Tipos de incidencia

| Tipo | Uso | Plantilla |
|---|---|---|
| Story | Valor que un usuario puede ver | `assets/user-story.md` |
| Bug | Comportamiento que viola un criterio | `assets/bug-report.md` |
| Spike | Pregunta con límite de tiempo | `assets/spike.md` |
| Task | Trabajo necesario sin valor visible para el usuario | Descripción breve y criterios |
| Epic | Grupo de historias que comparten un resultado | Objetivo y señal de éxito |

## Campos obligatorios

Área o plataforma, estimación (puntos), sprint, responsable, tipo, prioridad. Haz obligatorios la estimación y el área para salir de Backlog, no para crear el elemento.

## Tablero

Las columnas siguen los estados, con límites de trabajo en curso por columna. Filas (carriles) por área o por objetivo. Los elementos marcados destacan.

## Reglas de automatización

- Asigna un revisor cuando un elemento entra a In review (rotación circular dentro del área).
- Avisa al responsable cuando un elemento permanece en un estado más del doble de la mediana de ese estado (alerta de estancamiento).
- Marca los elementos sin responsable después de un día en un sprint.
- Pasa a Done solo cuando se sale del estado de pruebas; nunca cierres automáticamente sin evidencia.
- Avisa al líder del proyecto cuando un elemento permanece marcado como Bloqueado más de un día hábil.

## Dashboards y métricas

| Dashboard | Muestra | Lector |
|---|---|---|
| Sprint | Burndown, elementos por estado, elementos marcados | Equipo, a diario |
| Flujo | Tiempo de ciclo, rendimiento (throughput), elementos con antigüedad | Equipo, retrospectiva |
| Entrega | Tendencia de velocidad, precisión del compromiso, arrastre | Líder del proyecto |
| Calidad | Defectos abiertos por severidad, defectos escapados | Equipo y patrocinador |

Las definiciones de métricas viven en `/pm:analytics`; las métricas del sprint en `/pm:cadence`. No inventes un segundo significado para una métrica.

## Versión con archivos simples

Una carpeta `tracker/` con un archivo por elemento (front matter: id, type, state, area, estimate, sprint, owner, flagged) más los registros de impedimentos y de sprints. Un cambio de estado edita el front matter y la fecha.

## Cómo saber que funcionó

- Cada estado tiene una regla de entrada y de salida por escrito y ningún elemento está en un estado sin definir.
- Un elemento no puede entrar a un sprint sin estimación y área.
- Cada métrica de los dashboards se remonta a una definición escrita.
